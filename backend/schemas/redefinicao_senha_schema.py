from pydantic import BaseModel, EmailStr


class EsqueciSenhaRequest(BaseModel):
    email: EmailStr


class ValidarTokenRequest(BaseModel):
    token: str


class RedefinirSenhaRequest(BaseModel):
    token: str

    nova_senha: str
