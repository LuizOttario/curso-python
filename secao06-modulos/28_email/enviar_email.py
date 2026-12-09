"""Exercício 28: e-mail automático com template HTML.

Uso: python enviar_email.py destinatario [--enviar]
Sem --enviar, só mostra a mensagem pronta.
"""

import argparse
import html
import os
import smtplib
import ssl
from datetime import date
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from string import Template

from dotenv import load_dotenv

PASTA = Path(__file__).parent


def preencher_template(nome: str, valor: str, data: str) -> str:
    """Preenche o template HTML com os dados do cliente."""
    template = Template((PASTA / 'template.html').read_text(encoding='utf-8'))
    return template.substitute(
        nome=html.escape(nome), valor=html.escape(valor), data=html.escape(data)
    )


def montar_mensagem(remetente: str, destinatario: str, corpo: str) -> MIMEMultipart:
    """Monta a mensagem MIME."""
    mensagem = MIMEMultipart()
    mensagem['From'] = remetente
    mensagem['To'] = destinatario
    mensagem['Subject'] = 'Sua fatura chegou'
    mensagem.attach(MIMEText(corpo, 'html', 'utf-8'))
    return mensagem


def enviar(mensagem: MIMEMultipart, usuario: str, senha: str) -> None:
    """Envia a mensagem por SMTP com TLS."""
    servidor = os.getenv('SMTP_SERVIDOR', 'smtp.gmail.com')
    porta = int(os.getenv('SMTP_PORTA', '587'))
    with smtplib.SMTP(servidor, porta, timeout=30) as smtp:
        smtp.starttls(context=ssl.create_default_context())
        smtp.login(usuario, senha)
        smtp.send_message(mensagem)


def main() -> None:
    """Monta o e-mail e envia somente se for pedido."""
    parser = argparse.ArgumentParser(description='Envia um e-mail com template.')
    parser.add_argument('destinatario')
    parser.add_argument('--nome', default='Cliente')
    parser.add_argument('--valor', default='R$ 1.234,56')
    parser.add_argument('--enviar', action='store_true', help='envia de verdade')
    args = parser.parse_args()

    load_dotenv(PASTA / '.env')
    usuario = os.getenv('EMAIL_USUARIO', '')
    senha = os.getenv('EMAIL_SENHA', '')
    corpo = preencher_template(args.nome, args.valor, f'{date.today():%d/%m/%Y}')

    if not args.enviar:
        print(corpo)
        return
    if not usuario or not senha:
        parser.error('preencha EMAIL_USUARIO e EMAIL_SENHA no arquivo .env')
    enviar(montar_mensagem(usuario, args.destinatario, corpo), usuario, senha)
    print('E-mail enviado.')


if __name__ == '__main__':
    main()
