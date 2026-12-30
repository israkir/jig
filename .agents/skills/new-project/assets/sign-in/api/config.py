"""Settings of the sign-in. A combination that is not safe stops the start."""

from collections.abc import Mapping
from dataclasses import dataclass
from urllib.parse import urlsplit

_LOOPBACK = {"127.0.0.1", "localhost", "::1"}


@dataclass(frozen=True)
class SignInSettings:
    web_origin: str
    google_client_id: str
    google_client_secret: str
    local_agent: bool

    @property
    def google(self) -> bool:
        return bool(self.google_client_id)

    @property
    def secure_cookies(self) -> bool:
        return self.web_origin.startswith("https://")

    @property
    def google_redirect_uri(self) -> str:
        """The web app proxies this path to the API. Register exactly this URI with Google."""
        return f"{self.web_origin}/api/auth/google/callback"


def sign_in_settings(env: Mapping[str, str]) -> SignInSettings:
    settings = SignInSettings(
        web_origin=(env.get("WEB_ORIGIN") or "http://127.0.0.1:{{web_port}}").rstrip("/"),
        google_client_id=env.get("GOOGLE_CLIENT_ID", ""),
        google_client_secret=env.get("GOOGLE_CLIENT_SECRET", ""),
        local_agent=env.get("LOCAL_AGENT", "") == "1",
    )
    production = env.get("APP_ENV", "") != ""
    loopback = urlsplit(settings.web_origin).hostname in _LOOPBACK
    if bool(settings.google_client_id) != bool(settings.google_client_secret):
        raise RuntimeError("Google sign-in needs GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET.")
    if settings.local_agent and (production or not loopback):
        raise RuntimeError("LOCAL_AGENT is for a developer's machine. Unset it here.")
    if production and not settings.google:
        raise RuntimeError("Production needs GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET.")
    if (production or not loopback) and not settings.secure_cookies:
        raise RuntimeError("WEB_ORIGIN must be the https:// address of the web app.")
    return settings
