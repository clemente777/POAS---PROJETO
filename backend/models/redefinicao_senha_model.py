from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from backend.database.database import Base


class RedefinicaoSenha(Base):
    """
    Solicitação de redefinição de senha ("esqueci minha senha").

    O token enviado por e-mail NUNCA é salvo: guardamos apenas o hash
    SHA-256 dele. Assim, mesmo que o banco vaze, os links não funcionam.

    Datas (expira_em e usado_em) são gravadas em UTC.
    """

    __tablename__ = "redefinicoes_senha"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    usuario_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("usuarios.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    token_hash: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)

    expira_em: Mapped[datetime] = mapped_column(DateTime, nullable=False)

    usado_em: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    criado_em: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )
