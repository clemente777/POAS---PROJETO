
"""cria tabela redeficoes senha

Revision ID: b0ebf890a315
Revises: a52ae4ce2211
Create Date: 2026-12-03 13:29:02.778501
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "b0ebf890a315"
down_revision: str | Sequence[str] | None = "a52ae4ce2211"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "redefinicoes_senha",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("usuario_id", sa.Integer(), nullable=False),
        sa.Column("token_hash", sa.String(length=64), nullable=False),
        sa.Column("expira_em", sa.DateTime(), nullable=False),
        sa.Column("usado_em", sa.DateTime(), nullable=True),
        sa.Column(
            "criado_em",
            sa.DateTime(),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["usuario_id"],
            ["usuarios.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("token_hash"),
    )

    op.create_index(
        "ix_redefinicoes_senha_usuario_id",
        "redefinicoes_senha",
        ["usuario_id"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        "ix_redefinicoes_senha_usuario_id",
        table_name="redefinicoes_senha",
    )
    op.drop_table("redefinicoes_senha")
