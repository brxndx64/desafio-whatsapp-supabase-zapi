"""envio de mensagens de texto via Z-API"""
import logging
import re

import requests

import config

logger = logging.getLogger(__name__)


def _so_digitos(telefone: str) -> str:
    """remove espacos, tracos, parenteses e '+' do numero

    a Z-API espera apenas digitos, ex: '5527997120349'
    """
    return re.sub(r"\D", "", telefone)


_URL_BASE = (
    f"https://api.z-api.io/instances/{config.ZAPI_INSTANCE_ID}"
    f"/token/{config.ZAPI_INSTANCE_TOKEN}/send-text"
)


_TIMEOUT = 30


def enviar_mensagem(telefone: str, mensagem: str) -> bool:
    """
    envia uma mensagem de texto para um numero

    retorna True se a Z-API aceitou o envio, False caso contrario
    nao levanta excecao: loga o erro e devolve False para nao
    derrubar o envio dos demais contatos
    """
    headers = {
        "Content-Type": "application/json",
        "Client-Token": config.ZAPI_CLIENT_TOKEN,
    }
    payload = {"phone": _so_digitos(telefone), "message": mensagem}

    try:
        resposta = requests.post(_URL_BASE, json=payload, headers=headers, timeout=_TIMEOUT)
        resposta.raise_for_status()
    except requests.RequestException as erro:
        logger.error("Falha ao enviar para %s: %s", telefone, erro)
        return False

    logger.info("Mensagem aceita pela Z-API para %s.", telefone)
    return True
