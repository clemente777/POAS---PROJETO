from datetime import datetime

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from backend.models.redefinicao_senha_model import RedefinicaoSenha
from backend.models.usuario_model import Usuarios


class RedefinicaoSenhaRepository:
    """Acesso ao banco de dados das redefinições de senha."""

    def __init__(self, session: Session):
        self.session = session

    # ==========================================================
    # BUSCAR POR HASH DO TOKEN
    # ==========================================================

    def buscar_por_hash(self, token_hash: str):
        return self.session.scalar(
            select(RedefinicaoSenha).where(RedefinicaoSenha.token_hash == token_hash)
        )

    # ==========================================================
    # EXISTE SOLICITAÇÃO RECENTE (ANTI-SPAM)
    # ==========================================================

    def existe_pendente_expirando_apos(self, usuario_id: int, limite: datetime):
        """
        Retorna True se o usuário tem um link ainda não usado que expira
        depois de `limite` (ou seja, foi criado há pouco tempo).
        """

        consulta = (
            select(RedefinicaoSenha.id)
            .where(RedefinicaoSenha.usuario_id == usuario_id)
            .where(RedefinicaoSenha.usado_em.is_(None))
            .where(RedefinicaoSenha.expira_em > limite)
            .limit(1)
        )

        return self.session.scalar(consulta) is not None

    # ==========================================================
    # CRIAR (INVALIDANDO LINKS ANTERIORES)
    # ==========================================================

    def criar_invalidando_anteriores(
        self,
        usuario_id: int,
        token_hash: str,
        expira_em: datetime,
        agora: datetime,
    ):
        """Invalida os links pendentes do usuário e cria o novo, numa só transação."""

        try:
            self.session.execute(
                update(RedefinicaoSenha)
                .where(RedefinicaoSenha.usuario_id == usuario_id)
                .where(RedefinicaoSenha.usado_em.is_(None))
                .values(usado_em=agora)
            )

            redefinicao = RedefinicaoSenha(
                usuario_id=usuario_id,
                token_hash=token_hash,
                expira_em=expira_em,
            )

            self.session.add(redefinicao)
            self.session.commit()

            return redefinicao

        except Exception:
            self.session.rollback()
            raise

    # ==========================================================
    # SALVAR NOVA SENHA E CONSUMIR O TOKEN
    # ==========================================================

    def salvar_nova_senha(
        self,
        usuario: Usuarios,
        senha_hash: str,
        agora: datetime,
    ):
        """
        Troca a senha e marca o token (e qualquer outro pendente do usuário)
        como usado. Tudo numa única transação: ou grava tudo, ou nada.
        """

        try:
            usuario.senha_hash = senha_hash

            self.session.execute(
                update(RedefinicaoSenha)
                .where(RedefinicaoSenha.usuario_id == usuario.id)
                .where(RedefinicaoSenha.usado_em.is_(None))
                .values(usado_em=agora)
            )

            self.session.commit()

        except Exception:
            self.session.rollback()
            raise
