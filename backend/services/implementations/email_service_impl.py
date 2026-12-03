import logging
import os
import smtplib
from email.message import EmailMessage
from html import escape

logger = logging.getLogger(__name__)


class EmailServiceImpl:
    """
    Envio de e-mails do sistema.

    Configuração pelo arquivo .env:

        SMTP_HOST=smtp.gmail.com
        SMTP_PORT=587
        SMTP_USER=seu_email@gmail.com
        SMTP_PASSWORD=senha_de_app
        SMTP_FROM=PetOnline 24h <seu_email@gmail.com>   (opcional)
        SMTP_TLS=true                                   (opcional)
        FRONTEND_URL=http://localhost:5173

    Se SMTP_HOST não estiver configurado (modo desenvolvimento), o e-mail
    NÃO é enviado: o link aparece no terminal do back-end.
    """

    # ==========================================================
    # LINK DE REDEFINIÇÃO
    # ==========================================================

    def montar_link_redefinicao(self, token: str):
        base = os.getenv("FRONTEND_URL", "http://localhost:5173").rstrip("/")

        return f"{base}/redefinir-senha?token={token}"

    # ==========================================================
    # E-MAIL DE REDEFINIÇÃO DE SENHA
    # ==========================================================

    def enviar_redefinicao_senha(self, destinatario: str, nome: str, token: str):
        """
        Nunca levanta exceção: roda em segundo plano e, se falhar, apenas
        registra o erro (o usuário sempre recebe a mesma resposta).
        """

        link = self.montar_link_redefinicao(token)

        host = os.getenv("SMTP_HOST")

        if not host:
            logger.warning(
                "SMTP_HOST não configurado. Link de redefinição para %s: %s",
                destinatario,
                link,
            )
            return

        mensagem = EmailMessage()

        mensagem["Subject"] = "Redefinição de senha - PetOnline 24h"
        mensagem["From"] = os.getenv("SMTP_FROM") or os.getenv("SMTP_USER", "")
        mensagem["To"] = destinatario

        mensagem.set_content(
            f"Olá, {nome}!\n\n"
            "Recebemos um pedido para redefinir a senha da sua conta.\n"
            "Para criar uma nova senha, acesse o link abaixo "
            "(válido por 30 minutos):\n\n"
            f"{link}\n\n"
            "Se você não fez esse pedido, ignore este e-mail: "
            "sua senha continua a mesma.\n\n"
            "PetOnline 24h"
        )

        mensagem.add_alternative(
            f"""\
<div style="font-family: Arial, Helvetica, sans-serif; color: #1f2937;">
  <h2 style="color: #0d8297;">Redefinição de senha</h2>
  <p>Olá, {escape(nome)}!</p>
  <p>Recebemos um pedido para redefinir a senha da sua conta.</p>
  <p>
    <a href="{escape(link)}"
       style="display: inline-block; padding: 12px 24px; background: #ff4f8b;
              color: #ffffff; text-decoration: none; border-radius: 24px;
              font-weight: bold;">
      Criar nova senha
    </a>
  </p>
  <p>Este link é válido por <strong>30 minutos</strong>.</p>
  <p style="color: #6b7280; font-size: 14px;">
    Se você não fez esse pedido, ignore este e-mail: sua senha continua a mesma.
  </p>
</div>
""",
            subtype="html",
        )

        try:
            self._enviar(host, mensagem)

        except Exception:
            logger.exception("Falha ao enviar e-mail de redefinição de senha.")

    # ==========================================================
    # ENVIO SMTP
    # ==========================================================

    def _enviar(self, host: str, mensagem: EmailMessage):
        porta = int(os.getenv("SMTP_PORT", "587"))
        usuario = os.getenv("SMTP_USER")
        senha = os.getenv("SMTP_PASSWORD")
        usar_tls = os.getenv("SMTP_TLS", "true").lower() != "false"

        if porta == 465:
            with smtplib.SMTP_SSL(host, porta, timeout=15) as servidor:
                if usuario:
                    servidor.login(usuario, senha or "")

                servidor.send_message(mensagem)

            return

        with smtplib.SMTP(host, porta, timeout=15) as servidor:
            servidor.ehlo()

            if usar_tls:
                servidor.starttls()
                servidor.ehlo()

            if usuario:
                servidor.login(usuario, senha or "")

            servidor.send_message(mensagem)
