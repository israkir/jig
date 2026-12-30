"""Sign-in routes. The browser reaches them through the web app, which passes them on.

Google is the way in for people. The local agent account exists only while LOCAL_AGENT is on.
"""

import base64
import json
import logging
import secrets
from urllib.parse import urlencode

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse, Response

from app.config import SignInSettings
from app.domain.sign_in import (
    Accounts,
    EmailTaken,
    Google,
    GoogleRejected,
    GoogleUnavailable,
    User,
    safe_next,
)

# A cookie is sent to every port of a host, so its name starts with the project's name.
SESSION_COOKIE = "{{db}}_session"
HANDSHAKE_COOKIE = "{{db}}_google"
HANDSHAKE_PATH = "/api/auth/google"
SESSION_SECONDS = 30 * 24 * 3600
HANDSHAKE_SECONDS = 600

log = logging.getLogger("app.sign_in")


def session_token(request: Request) -> str:
    return request.cookies.get(SESSION_COOKIE, "")


def sign_in_router(
    settings: SignInSettings, google: Google | None, accounts: Accounts
) -> APIRouter:
    router = APIRouter(prefix="/api/auth")

    def refuse(cause: str, next_path: str) -> Response:
        """Back to the sign-in page, which explains the cause."""
        log.warning("sign_in_refused cause=%s", cause)
        query = urlencode({"error": cause, "next": next_path})
        return RedirectResponse(f"/login?{query}", status_code=303)

    def enter(user: User, method: str, next_path: str) -> Response:
        response = RedirectResponse(next_path, status_code=303)
        response.set_cookie(
            SESSION_COOKIE,
            accounts.open_session(user.id),
            max_age=SESSION_SECONDS,
            httponly=True,
            secure=settings.secure_cookies,
            samesite="lax",
        )
        log.info("signed_in user_id=%s method=%s", user.id, method)
        return response

    def require_own_page(request: Request) -> None:
        """A change comes from a page of this app. Another site cannot fake its Origin."""
        if request.headers.get("origin") != settings.web_origin:
            raise HTTPException(403, "This request must come from the web app.")

    @router.get("/options")
    def options() -> dict[str, bool]:
        return {"google": google is not None, "agent": settings.local_agent}

    @router.get("/session")
    def session(request: Request) -> dict[str, str]:
        user = accounts.session_user(session_token(request))
        if user is None:
            raise HTTPException(401, "Not signed in.")
        return {"id": user.id, "email": user.email}

    @router.post("/sign-out")
    def sign_out(request: Request) -> Response:
        require_own_page(request)
        accounts.end_session(session_token(request))
        response = RedirectResponse("/login", status_code=303)
        response.delete_cookie(SESSION_COOKIE)
        return response

    @router.post("/agent")
    def agent(request: Request, next: str | None = None) -> Response:
        if not settings.local_agent:
            raise HTTPException(404, "Not Found")
        require_own_page(request)
        return enter(accounts.agent(), "agent", safe_next(next))

    @router.get("/google")
    def google_start(next: str | None = None) -> Response:
        next_path = safe_next(next)
        if google is None:
            return refuse("unavailable", next_path)
        started = {
            "state": secrets.token_urlsafe(32),
            "nonce": secrets.token_urlsafe(32),
            "verifier": secrets.token_urlsafe(48),
        }
        response = RedirectResponse(google.authorization_url(**started), status_code=303)
        # Only the browser that starts a sign-in can finish it.
        response.set_cookie(
            HANDSHAKE_COOKIE,
            base64.urlsafe_b64encode(json.dumps({**started, "next": next_path}).encode()).decode(),
            max_age=HANDSHAKE_SECONDS,
            path=HANDSHAKE_PATH,
            httponly=True,
            secure=settings.secure_cookies,
            samesite="lax",
        )
        return response

    @router.get("/google/callback")
    def google_callback(
        request: Request, code: str = "", state: str = "", error: str = ""
    ) -> Response:
        response = _finish(request, code, state, error)
        response.delete_cookie(HANDSHAKE_COOKIE, path=HANDSHAKE_PATH)
        return response

    def _finish(request: Request, code: str, state: str, error: str) -> Response:
        started = _handshake(request.cookies.get(HANDSHAKE_COOKIE, ""))
        next_path = safe_next(started.get("next"))
        if google is None:
            return refuse("unavailable", next_path)
        if not started or not secrets.compare_digest(started["state"].encode(), state.encode()):
            return refuse("expired", next_path)
        if error or not code:
            return refuse("declined", next_path)
        try:
            profile = google.exchange(code, verifier=started["verifier"], nonce=started["nonce"])
            if not profile.email_verified:
                return refuse("unverified", next_path)
            user = accounts.google_user(profile.user_id, profile.email)
        except GoogleRejected:
            return refuse("rejected", next_path)
        except GoogleUnavailable as reason:
            log.error("google_unavailable reason=%s", reason)
            return refuse("unavailable", next_path)
        except EmailTaken:
            return refuse("taken", next_path)
        return enter(user, "google", next_path)

    return router


def _handshake(cookie: str) -> dict[str, str]:
    try:
        started = json.loads(base64.urlsafe_b64decode(cookie))
    except ValueError:
        return {}
    names = ("state", "nonce", "verifier", "next")
    if not isinstance(started, dict) or not all(
        isinstance(started.get(name), str) and started[name] for name in names
    ):
        return {}
    return started
