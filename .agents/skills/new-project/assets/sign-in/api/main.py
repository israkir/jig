"""HTTP entrypoint. Run with `uv run uvicorn app.main:app --host 127.0.0.1 --port {{api_port}}`."""

import os

from app.api.routes import create_app
from app.api.sign_in import sign_in_router
from app.config import sign_in_settings
from app.infrastructure.accounts import PostgresAccountsRepository
from app.infrastructure.google import GoogleSignIn

settings = sign_in_settings(os.environ)
google = (
    GoogleSignIn(
        settings.google_client_id, settings.google_client_secret, settings.google_redirect_uri
    )
    if settings.google
    else None
)

app = create_app()
app.include_router(sign_in_router(settings, google, PostgresAccountsRepository()))
