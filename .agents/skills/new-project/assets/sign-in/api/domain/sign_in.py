"""Rules of the sign-in, and the ports it needs."""

from dataclasses import dataclass
from typing import Protocol
from urllib.parse import urlsplit

# One synthetic person for checking a running app on a developer's machine. It has no password.
# Google can never verify a .test address (RFC 2606), so it cannot belong to anybody.
AGENT_EMAIL = "agent@{{slug}}.test"
AFTER_SIGN_IN = "/"


class GoogleRejected(Exception):
    """Google answered, and the answer names nobody we can trust."""


class GoogleUnavailable(Exception):
    """Google did not answer, or refused this service and not the person."""


class EmailTaken(Exception):
    """The email belongs to another Google account."""


@dataclass(frozen=True)
class GoogleProfile:
    user_id: str
    email: str
    email_verified: bool


@dataclass(frozen=True)
class User:
    id: str
    email: str


class Google(Protocol):
    def authorization_url(self, *, state: str, nonce: str, verifier: str) -> str: ...

    def exchange(self, code: str, *, verifier: str, nonce: str) -> GoogleProfile: ...


class Accounts(Protocol):
    def google_user(self, google_user_id: str, email: str) -> User: ...

    def agent(self) -> User: ...

    def open_session(self, user_id: str) -> str: ...

    def session_user(self, token: str) -> User | None: ...

    def end_session(self, token: str) -> None: ...


def safe_next(raw: str | None) -> str:
    """A return path that stays in the app. Browsers read `//host` and `/\\host` as another site
    and drop control characters."""
    if not raw or len(raw) > 512 or not raw.startswith("/") or raw.startswith("//"):
        return AFTER_SIGN_IN
    if "\\" in raw or not raw.isprintable() or urlsplit(raw).path == "/login":
        return AFTER_SIGN_IN
    return raw
