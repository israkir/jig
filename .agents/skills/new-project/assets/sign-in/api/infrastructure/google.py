"""Google sign-in: OpenID Connect authorization code flow with PKCE and a nonce.

The ID token comes from Google's token endpoint over TLS, which OpenID Connect Core 3.1.3.7 allows
in place of a signature check. Issuer, audience, expiry, and nonce are still checked here.
"""

import base64
import hashlib
import json
import secrets
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Mapping
from typing import Any
from urllib.parse import urlencode

from app.domain.sign_in import GoogleProfile, GoogleRejected, GoogleUnavailable

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
ISSUERS = ("https://accounts.google.com", "accounts.google.com")
LEEWAY_SECONDS = 30

# Status and body of a form post.
Post = Callable[[str, Mapping[str, str]], tuple[int, bytes]]


def post_form(url: str, form: Mapping[str, str]) -> tuple[int, bytes]:
    request = urllib.request.Request(url, data=urlencode(form).encode())
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()
    except OSError as error:
        raise GoogleUnavailable("Google did not answer.") from error


class GoogleSignIn:
    def __init__(
        self, client_id: str, client_secret: str, redirect_uri: str, post: Post = post_form
    ) -> None:
        self._client_id = client_id
        self._client_secret = client_secret
        self._redirect_uri = redirect_uri
        self._post = post

    def authorization_url(self, *, state: str, nonce: str, verifier: str) -> str:
        digest = hashlib.sha256(verifier.encode()).digest()
        query = {
            "client_id": self._client_id,
            "redirect_uri": self._redirect_uri,
            "response_type": "code",
            "scope": "openid email",
            "state": state,
            "nonce": nonce,
            "code_challenge": base64.urlsafe_b64encode(digest).rstrip(b"=").decode(),
            "code_challenge_method": "S256",
            "prompt": "select_account",
        }
        return f"{AUTH_URL}?{urlencode(query)}"

    def exchange(self, code: str, *, verifier: str, nonce: str) -> GoogleProfile:
        status, raw = self._post(
            TOKEN_URL,
            {
                "grant_type": "authorization_code",
                "code": code,
                "client_id": self._client_id,
                "client_secret": self._client_secret,
                "redirect_uri": self._redirect_uri,
                "code_verifier": verifier,
            },
        )
        if status >= 500:
            raise GoogleUnavailable("Google did not answer.")
        body = _json_object(raw)
        if status != 200:
            # RFC 6749 5.2: a used or expired code is this person's sign-in. The rest is our setup.
            if body.get("error") == "invalid_grant":
                raise GoogleRejected("Google refused the code.")
            raise GoogleUnavailable("Google refused this service. Check its client and URI.")
        return self._profile(_claims(body.get("id_token")), nonce)

    def _profile(self, claims: dict[str, Any], nonce: str) -> GoogleProfile:
        audience = claims.get("aud")
        expires = claims.get("exp")
        user_id, email = claims.get("sub"), claims.get("email")
        trusted = (
            claims.get("iss") in ISSUERS
            and (
                audience == self._client_id
                or (isinstance(audience, list) and self._client_id in audience)
            )
            and isinstance(expires, int)
            and time.time() <= expires + LEEWAY_SECONDS
            and secrets.compare_digest(str(claims.get("nonce", "")).encode(), nonce.encode())
        )
        if not trusted or not isinstance(user_id, str) or not isinstance(email, str):
            raise GoogleRejected("The ID token cannot be trusted.")
        if not user_id or not email:
            raise GoogleRejected("The ID token names nobody.")
        return GoogleProfile(user_id, email.lower(), claims.get("email_verified") is True)


def _json_object(raw: bytes) -> dict[str, Any]:
    try:
        body = json.loads(raw)
    except ValueError as error:
        raise GoogleRejected("Google's answer is not readable.") from error
    if not isinstance(body, dict):
        raise GoogleRejected("Google's answer is not readable.")
    return body


def _claims(id_token: object) -> dict[str, Any]:
    parts = id_token.split(".") if isinstance(id_token, str) else []
    if len(parts) != 3:
        raise GoogleRejected("Google sent no ID token.")
    try:
        payload = base64.urlsafe_b64decode(parts[1] + "=" * (-len(parts[1]) % 4))
    except ValueError as error:
        raise GoogleRejected("The ID token is not readable.") from error
    return _json_object(payload)
