"""Create the tables of the sign-in.

A user is overwritten in place and kept until the person asks for deletion. google_user_id is NULL
only for the local agent account. A session is written at sign-in, read on every request, and
deleted at sign-out or after it expires.

Revision ID: 0002
Revises: 0001
Create Date: 2026-01-01

"""

from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("SET LOCAL lock_timeout = '5s'")
    op.execute(
        """
        CREATE TABLE {{db}}.users (
            id uuid DEFAULT uuidv7() NOT NULL,
            email text NOT NULL,
            google_user_id text,
            created_at timestamptz DEFAULT now() NOT NULL,
            CONSTRAINT pk_users PRIMARY KEY (id),
            CONSTRAINT uq_users_email UNIQUE (email),
            CONSTRAINT uq_users_google_user_id UNIQUE (google_user_id),
            CONSTRAINT ck_users_email CHECK (email = lower(email) AND email <> '')
        );
        COMMENT ON TABLE {{db}}.users IS
            'One person who can sign in. Written by the API at the first sign-in.';
        COMMENT ON COLUMN {{db}}.users.google_user_id IS
            'Owned by Google: the sub claim. NULL for the local agent account.'
        """
    )
    op.execute(
        """
        CREATE TABLE {{db}}.sessions (
            token_hash bytea NOT NULL,
            user_id uuid NOT NULL,
            created_at timestamptz DEFAULT now() NOT NULL,
            expires_at timestamptz NOT NULL,
            CONSTRAINT pk_sessions PRIMARY KEY (token_hash),
            CONSTRAINT fk_sessions_user_id FOREIGN KEY (user_id)
                REFERENCES {{db}}.users (id) ON DELETE CASCADE
        );
        CREATE INDEX ix_sessions_user_id ON {{db}}.sessions (user_id);
        COMMENT ON TABLE {{db}}.sessions IS
            'One signed-in browser. Written by the API, deleted at sign-out or after expiry.';
        COMMENT ON COLUMN {{db}}.sessions.token_hash IS
            'SHA-256 of the token in the cookie.'
        """
    )


def downgrade() -> None:
    op.execute("DROP TABLE {{db}}.sessions")
    op.execute("DROP TABLE {{db}}.users")
