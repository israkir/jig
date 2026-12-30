"""Users and their sessions in Postgres."""

import hashlib
import secrets

import psycopg

from app.domain.sign_in import AGENT_EMAIL, EmailTaken, User
from app.infrastructure.db import database_url

FIND_GOOGLE_USER = """
SELECT id, email
FROM {{db}}.users
WHERE google_user_id = %s
"""
ADD_GOOGLE_USER = """
INSERT INTO {{db}}.users (email, google_user_id)
VALUES (%s, %s)
ON CONFLICT DO NOTHING
"""
ADD_AGENT = """
INSERT INTO {{db}}.users (email)
VALUES (%s)
ON CONFLICT DO NOTHING
"""
FIND_AGENT = """
SELECT id, email
FROM {{db}}.users
WHERE email = %s AND google_user_id IS NULL
"""
DELETE_EXPIRED_SESSIONS = """
DELETE FROM {{db}}.sessions
WHERE expires_at <= now()
"""
ADD_SESSION = """
INSERT INTO {{db}}.sessions (token_hash, user_id, expires_at)
VALUES (%s, %s, now() + interval '30 days')
"""
FIND_SESSION_USER = """
SELECT u.id, u.email
FROM {{db}}.sessions AS s
JOIN {{db}}.users AS u ON u.id = s.user_id
WHERE s.token_hash = %s AND s.expires_at > now()
"""
DELETE_SESSION = """
DELETE FROM {{db}}.sessions
WHERE token_hash = %s
"""


class PostgresAccountsRepository:
    def google_user(self, google_user_id: str, email: str) -> User:
        """The account of this Google user, made at the first sign-in."""
        with _connect() as connection:
            found = connection.execute(FIND_GOOGLE_USER, (google_user_id,)).fetchone()
            if found is None:
                connection.execute(ADD_GOOGLE_USER, (email, google_user_id))
                found = connection.execute(FIND_GOOGLE_USER, (google_user_id,)).fetchone()
        if found is None:
            raise EmailTaken
        return User(str(found[0]), found[1])

    def agent(self) -> User:
        with _connect() as connection:
            connection.execute(ADD_AGENT, (AGENT_EMAIL,))
            found = connection.execute(FIND_AGENT, (AGENT_EMAIL,)).fetchone()
        if found is None:
            raise RuntimeError("The agent account was not stored.")
        return User(str(found[0]), found[1])

    def open_session(self, user_id: str) -> str:
        token = secrets.token_urlsafe(32)
        with _connect() as connection:
            connection.execute(DELETE_EXPIRED_SESSIONS)
            connection.execute(ADD_SESSION, (_digest(token), user_id))
        return token

    def session_user(self, token: str) -> User | None:
        with _connect() as connection:
            found = connection.execute(FIND_SESSION_USER, (_digest(token),)).fetchone()
        return None if found is None else User(str(found[0]), found[1])

    def end_session(self, token: str) -> None:
        with _connect() as connection:
            connection.execute(DELETE_SESSION, (_digest(token),))


def _digest(token: str) -> bytes:
    """Only the hash is stored, so a copy of the table opens no session."""
    return hashlib.sha256(token.encode()).digest()


def _connect() -> psycopg.Connection:
    options = "-c statement_timeout=5000"
    return psycopg.connect(database_url(), connect_timeout=3, options=options)
