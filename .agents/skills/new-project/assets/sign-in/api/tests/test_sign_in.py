"""Sign-in: who gets in, and who is refused."""

import base64
import json
import time
from collections.abc import Mapping
from urllib.parse import parse_qs, urlsplit

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.sign_in import SESSION_COOKIE, sign_in_router
from app.config import sign_in_settings
from app.domain.sign_in import AGENT_EMAIL, EmailTaken, GoogleRejected, User, safe_next
from app.infrastructure.google import GoogleSignIn

WEB = "http://127.0.0.1:{{web_port}}"
GOOGLE = {"GOOGLE_CLIENT_ID": "client", "GOOGLE_CLIENT_SECRET": "secret"}
PRODUCTION = {"APP_ENV": "production", "WEB_ORIGIN": "https://app.example.com", **GOOGLE}


class MemoryAccounts:
    """Stands in for Postgres, which the tests do not need."""

    def __init__(self) -> None:
        self.users: dict[str, User] = {}
        self.sessions: dict[str, User] = {}

    def google_user(self, google_user_id: str, email: str) -> User:
        if google_user_id not in self.users:
            if any(user.email == email for user in self.users.values()):
                raise EmailTaken
            self.users[google_user_id] = User(google_user_id, email)
        return self.users[google_user_id]

    def agent(self) -> User:
        return self.users.setdefault("agent", User("agent", AGENT_EMAIL))

    def open_session(self, user_id: str) -> str:
        token = f"token-{len(self.sessions)}"
        self.sessions[token] = self.users[user_id]
        return token

    def session_user(self, token: str) -> User | None:
        return self.sessions.get(token)

    def end_session(self, token: str) -> None:
        self.sessions.pop(token, None)


class FakeGoogle:
    """Google's token endpoint. `nonce` is what the real one copies from the first request."""

    def __init__(self, **claims: object) -> None:
        self.claims = claims
        self.nonce = ""

    def post(self, _url: str, form: Mapping[str, str]) -> tuple[int, bytes]:
        if form["code"] == "used":
            return 400, b'{"error": "invalid_grant"}'
        claims = {
            "iss": "https://accounts.google.com",
            "aud": "client",
            "exp": int(time.time()) + 60,
            "nonce": self.nonce,
            "sub": "123",
            "email": "Ada@Example.com",
            "email_verified": True,
            **self.claims,
        }
        payload = base64.urlsafe_b64encode(json.dumps(claims).encode()).rstrip(b"=").decode()
        return 200, json.dumps({"id_token": f"e30.{payload}.sig"}).encode()


def browser(
    env: Mapping[str, str], google: FakeGoogle | None = None, accounts: MemoryAccounts | None = None
) -> TestClient:
    settings = sign_in_settings(env)
    client = (
        GoogleSignIn("client", "secret", settings.google_redirect_uri, google.post)
        if google
        else None
    )
    app = FastAPI()
    app.include_router(sign_in_router(settings, client, accounts or MemoryAccounts()))
    return TestClient(app, base_url=settings.web_origin, follow_redirects=False)


def google_sign_in(client: TestClient, google: FakeGoogle, code: str = "code") -> str:
    """Run the whole flow and return where the browser ends up."""
    start = client.get("/api/auth/google", params={"next": "/reports"})
    query = parse_qs(urlsplit(start.headers["location"]).query)
    google.nonce = query["nonce"][0]
    answer = client.get(
        "/api/auth/google/callback", params={"code": code, "state": query["state"][0]}
    )
    return answer.headers["location"]


def test_google_opens_a_session_and_sign_out_ends_it() -> None:
    google = FakeGoogle()
    client = browser(PRODUCTION, google)
    assert google_sign_in(client, google) == "/reports"
    assert client.get("/api/auth/session").json()["email"] == "ada@example.com"

    token = client.cookies[SESSION_COOKIE]
    assert client.post("/api/auth/sign-out").status_code == 403
    client.post("/api/auth/sign-out", headers={"origin": PRODUCTION["WEB_ORIGIN"]})
    client.cookies.set(SESSION_COOKIE, token)
    assert client.get("/api/auth/session").status_code == 401


def test_cookies_are_closed_to_scripts_and_plain_http() -> None:
    google = FakeGoogle()
    cookie = browser(PRODUCTION, google).get("/api/auth/google").headers["set-cookie"]
    assert "HttpOnly" in cookie and "Secure" in cookie and "SameSite=lax" in cookie


@pytest.mark.parametrize(
    ("claims", "code", "cause"),
    [
        ({"email_verified": False}, "code", "unverified"),
        ({"aud": "another-app"}, "code", "rejected"),
        ({"iss": "https://evil.example"}, "code", "rejected"),
        ({"exp": 1}, "code", "rejected"),
        ({"nonce": "replayed"}, "code", "rejected"),
        ({"sub": ""}, "code", "rejected"),
        ({}, "used", "rejected"),
        ({}, "", "declined"),
    ],
)
def test_google_refusals_open_no_session(claims: dict[str, object], code: str, cause: str) -> None:
    google = FakeGoogle(**claims)
    client = browser(GOOGLE, google)
    assert google_sign_in(client, google, code) == f"/login?error={cause}&next=%2Freports"
    assert SESSION_COOKIE not in client.cookies


def test_only_the_browser_that_started_can_finish() -> None:
    google = FakeGoogle()
    client = browser(GOOGLE, google)
    state = parse_qs(urlsplit(client.get("/api/auth/google").headers["location"]).query)["state"][0]
    client.cookies.clear()
    answer = client.get("/api/auth/google/callback", params={"code": "code", "state": state})
    assert "error=expired" in answer.headers["location"]


def test_an_email_of_another_google_account_is_refused() -> None:
    accounts = MemoryAccounts()
    google_sign_in(browser(GOOGLE, first := FakeGoogle(), accounts), first)
    second = FakeGoogle(sub="456")
    assert "error=taken" in google_sign_in(browser(GOOGLE, second, accounts), second)


def test_agent_signs_in_only_when_switched_on() -> None:
    client = browser({"LOCAL_AGENT": "1"})
    assert client.get("/api/auth/options").json() == {"google": False, "agent": True}
    assert client.post("/api/auth/agent").status_code == 403
    answer = client.post("/api/auth/agent?next=/reports", headers={"origin": WEB})
    assert answer.headers["location"] == "/reports"
    assert client.get("/api/auth/session").json()["email"] == AGENT_EMAIL

    for env in ({}, PRODUCTION):
        off = browser(env)
        assert off.get("/api/auth/options").json()["agent"] is False
        assert off.post("/api/auth/agent", headers={"origin": WEB}).status_code == 404


@pytest.mark.parametrize(
    "env",
    [
        {**PRODUCTION, "LOCAL_AGENT": "1"},
        {"LOCAL_AGENT": "1", "WEB_ORIGIN": "https://app.example.com"},
        {"APP_ENV": "production", "WEB_ORIGIN": "https://app.example.com"},
        {**PRODUCTION, "WEB_ORIGIN": "http://app.example.com"},
        {"GOOGLE_CLIENT_ID": "client"},
    ],
)
def test_unsafe_settings_stop_the_start(env: dict[str, str]) -> None:
    with pytest.raises(RuntimeError):
        sign_in_settings(env)


@pytest.mark.parametrize(
    "raw", [None, "", "reports", "https://evil.example", "//evil", "/\\evil", "/\t/evil", "/login"]
)
def test_next_never_leaves_the_app(raw: str | None) -> None:
    assert safe_next(raw) == "/"


def test_an_unreadable_answer_is_a_refusal() -> None:
    google = GoogleSignIn("client", "secret", WEB, lambda _url, _form: (200, b"<html>"))
    with pytest.raises(GoogleRejected):
        google.exchange("code", verifier="v", nonce="n")
