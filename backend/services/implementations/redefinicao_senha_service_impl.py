import hashlib
import secrets
from datetime import UTC, datetime, timedelta

from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError

from backend.auth.password import hash_password
from backend.repositories.redefinicao_senha_repository import (
    RedefinicaoSenhaRepository,
)
from backend.repositories.usuario_repository import UsuarioRepository

# Tempo de vida do link enviado por e-mail.
TOKEN_VALIDADE_MINUTOS = 30

# Tempo mínimo entre dois pedidos para o mesmo usuário (evita spam de e-mails).
COOLDOWN_SEGUNDOS = 60

SENHA_MINIMA = 6
SENHA_MAXIMA = 128

MENSAGEM_LINK_INVALIDO = (
    "Link inválido ou expirado. Solicite uma nova redefinição de senha."
)


def agora_utc() -> datetime:
    """Data/hora atual em UTC, sem fuso (o MySQL guarda DATETIME sem fuso)."""

    return datetime.now(UTC).replace(tzinfo=None)


class RedefinicaoSenhaServiceImpl:
    """
    Regras de negócio do "esqueci minha senha".

    Regras:

    • O token é aleatório, de uso único e expira em 30 minutos.
    • Somente o hash do token é salvo no banco.
    • A solicitação nunca revela se o e-mail existe (mesma resposta sempre).
    • Um novo pedido invalida os links anteriores do usuário.
    • Ao redefinir, todos os links pendentes do usuário são invalidados.
    """

    def __init__(
        self,
        repository: RedefinicaoSenhaRepository,
        usuario_repository: UsuarioRepository,
    ):
        self.repository = repository
        self.usuario_repository = usuario_repository

    # ==========================================================
    # AUXILIARES
    # ==========================================================

    @staticmethod
    def gerar_hash_token(token: str) -> str:
        return hashlib.sha256(token.encode("utf-8")).hexdigest()

    def _buscar_redefinicao_valida(self, token: str):
        token = (token or "").strip()

        if not token:
            raise HTTPException(status_code=400, detail=MENSAGEM_LINK_INVALIDO)

        redefinicao = self.repository.buscar_por_hash(self.gerar_hash_token(token))

        if (
            not redefinicao
            or redefinicao.usado_em is not None
            or redefinicao.expira_em <= agora_utc()
        ):
            raise HTTPException(status_code=400, detail=MENSAGEM_LINK_INVALIDO)

        return redefinicao

    # ==========================================================
    # SOLICITAR REDEFINIÇÃO
    # ==========================================================

    def solicitar(self, email: str):
        """
        Cria o token de redefinição.

        Retorna um dicionário com o token e os dados para o e-mail, ou None
        quando nada deve ser enviado (e-mail inexistente ou pedido repetido
        em menos de 60 segundos). Quem chama responde igual nos dois casos.
        """

        email = (email or "").strip().lower()

        usuario = self.usuario_repository.buscar_por_email(email)

        if not usuario:
            return None

        # Guardados antes do commit (que expira os atributos do objeto).
        usuario_id = usuario.id
        email_usuario = usuario.email
        nome_usuario = usuario.nome

        agora = agora_utc()

        # O pedido anterior foi criado há (VALIDADE - tempo restante) minutos.
        # Se ainda restam mais de (VALIDADE - COOLDOWN) minutos, foi há pouco.
        limite = (
            agora
            + timedelta(minutes=TOKEN_VALIDADE_MINUTOS)
            - timedelta(seconds=COOLDOWN_SEGUNDOS)
        )

        if self.repository.existe_pendente_expirando_apos(usuario_id, limite):
            return None

        token = secrets.token_urlsafe(32)

        try:
            self.repository.criar_invalidando_anteriores(
                usuario_id=usuario_id,
                token_hash=self.gerar_hash_token(token),
                expira_em=agora + timedelta(minutes=TOKEN_VALIDADE_MINUTOS),
                agora=agora,
            )

        except SQLAlchemyError as erro:
            raise HTTPException(
                status_code=500,
                detail="Erro ao solicitar a redefinição de senha.",
            ) from erro

        return {
            "token": token,
            "email": email_usuario,
            "nome": nome_usuario,
        }

    # ==========================================================
    # VALIDAR TOKEN (USADO PELA TELA ANTES DE PEDIR A NOVA SENHA)
    # ==========================================================

    def validar_token(self, token: str):
        self._buscar_redefinicao_valida(token)

        return {"valido": True}

    # ==========================================================
    # REDEFINIR SENHA
    # ==========================================================

    def redefinir(self, token: str, nova_senha: str):
        redefinicao = self._buscar_redefinicao_valida(token)

        if len(nova_senha) < SENHA_MINIMA:
            raise HTTPException(
                status_code=400,
                detail=f"A senha deve possuir no mínimo {SENHA_MINIMA} caracteres.",
            )

        if len(nova_senha) > SENHA_MAXIMA:
            raise HTTPException(
                status_code=400,
                detail=f"A senha deve possuir no máximo {SENHA_MAXIMA} caracteres.",
            )

        usuario = self.usuario_repository.buscar_por_id(redefinicao.usuario_id)

        if not usuario:
            raise HTTPException(status_code=400, detail=MENSAGEM_LINK_INVALIDO)

        try:
            self.repository.salvar_nova_senha(
                usuario=usuario,
                senha_hash=hash_password(nova_senha),
                agora=agora_utc(),
            )

        except SQLAlchemyError as erro:
            raise HTTPException(
                status_code=500,
                detail="Erro ao redefinir a senha.",
            ) from erro

        return {"mensagem": "Senha redefinida com sucesso."}
