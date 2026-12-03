from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy.orm import Session

from backend.database.database import get_session
from backend.repositories.redefinicao_senha_repository import (
    RedefinicaoSenhaRepository,
)
from backend.repositories.usuario_repository import UsuarioRepository
from backend.schemas.redefinicao_senha_schema import (
    EsqueciSenhaRequest,
    RedefinirSenhaRequest,
    ValidarTokenRequest,
)
from backend.services.implementations.email_service_impl import EmailServiceImpl
from backend.services.implementations.redefinicao_senha_service_impl import (
    RedefinicaoSenhaServiceImpl,
)

router = APIRouter(prefix="/senha", tags=["Senha"])

MENSAGEM_ESQUECI_SENHA = (
    "Se o e-mail estiver cadastrado, enviaremos um link para redefinir a senha."
)


# ==========================================================
# DEPENDÊNCIAS
# ==========================================================

SessionDep = Annotated[Session, Depends(get_session)]


def get_service(session: SessionDep):
    repository = RedefinicaoSenhaRepository(session)
    usuario_repository = UsuarioRepository(session)

    return RedefinicaoSenhaServiceImpl(
        repository=repository,
        usuario_repository=usuario_repository,
    )


RedefinicaoSenhaServiceDep = Annotated[
    RedefinicaoSenhaServiceImpl,
    Depends(get_service),
]


def get_email_service():
    return EmailServiceImpl()


EmailServiceDep = Annotated[
    EmailServiceImpl,
    Depends(get_email_service),
]


# ==========================================================
# ESQUECI MINHA SENHA
# ==========================================================


@router.post("/esqueci")
def esqueci_senha(
    dados: EsqueciSenhaRequest,
    background_tasks: BackgroundTasks,
    service: RedefinicaoSenhaServiceDep,
    email_service: EmailServiceDep,
):
    """
    Envia o link de redefinição por e-mail.

    Responde SEMPRE com a mesma mensagem, exista ou não o e-mail, para não
    revelar quais pessoas têm conta no sistema.
    """

    solicitacao = service.solicitar(dados.email)

    if solicitacao:
        # Em segundo plano: a resposta não demora mais quando o e-mail existe.
        background_tasks.add_task(
            email_service.enviar_redefinicao_senha,
            solicitacao["email"],
            solicitacao["nome"],
            solicitacao["token"],
        )

    return {"mensagem": MENSAGEM_ESQUECI_SENHA}


# ==========================================================
# VALIDAR LINK
# ==========================================================


@router.post("/validar-token")
def validar_token(
    dados: ValidarTokenRequest,
    service: RedefinicaoSenhaServiceDep,
):
    return service.validar_token(dados.token)


# ==========================================================
# REDEFINIR SENHA
# ==========================================================


@router.post("/redefinir")
def redefinir_senha(
    dados: RedefinirSenhaRequest,
    service: RedefinicaoSenhaServiceDep,
):
    return service.redefinir(dados.token, dados.nova_senha)
