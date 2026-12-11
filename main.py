from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware

from backend.database.seed import (
    criar_admin,
    criar_produtos_teste,
)
from backend.exceptions.handlers import tratar_validacao
from backend.models import *
from backend.routes import (
    agendamento_routes,
    animal_routes,
    aplicacao_vacina_routes,
    atendimento_routes,
    cadastro_routes,
    carrinho_routes,
    cliente_routes,
    dashboard_routes,
    item_carrinho_routes,
    login_routes,
    logout_routes,
    pedido_routes,
    produto_routes,
    senha_routes,
    usuario_routes,
    vacina_routes,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_admin()
    criar_produtos_teste()

    yield


app = FastAPI(lifespan=lifespan)

# Tratamento personalizado de erros de validação.
app.add_exception_handler(
    RequestValidationError,
    tratar_validacao,
)


# Configuração de acesso do frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://10.144.8.227:5173",
        "http://10.145.6.7:5173",
        "http://10.145.12.33:5173",
        "http://172.20.10.2:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
        "http://10.145.12.33:4173",
    ],
    allow_origin_regex=(
        r"^http://(192\.168\.\d+\.\d+|10\.\d+\.\d+\.\d+|172\."
        r"(1[6-9]|2\d|3[01])\.\d+\.\d+):(5173|4173)$"
    ),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(cadastro_routes.router)
app.include_router(login_routes.router)
app.include_router(logout_routes.router)
app.include_router(usuario_routes.router)
app.include_router(cliente_routes.router)
app.include_router(animal_routes.router)
app.include_router(agendamento_routes.router)
app.include_router(atendimento_routes.router)
app.include_router(produto_routes.router)
app.include_router(carrinho_routes.router)
app.include_router(item_carrinho_routes.router)
app.include_router(dashboard_routes.router)
app.include_router(aplicacao_vacina_routes.router)
app.include_router(vacina_routes.router)
app.include_router(pedido_routes.router)
app.include_router(senha_routes.router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
