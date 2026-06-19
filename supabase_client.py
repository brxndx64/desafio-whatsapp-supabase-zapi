"""acesso aos dados de contatos no Supabase"""
import logging

from supabase import Client, create_client

import config

logger = logging.getLogger(__name__)


def _conectar() -> Client:
    """cria o cliente do Supabase usando URL e chave do .env."""
    return create_client(config.SUPABASE_URL, config.SUPABASE_KEY)


def buscar_contatos(limite: int) -> list[dict]:
    """
    retorna ate `limite` contatos ativos da tabela configurada

    espera que a tabela tenha pelo menos as colunas: nome, telefone
    """
    supabase = _conectar()
    logger.info("Buscando ate %d contatos na tabela '%s'...", limite, config.SUPABASE_TABLE)

    resposta = (
        supabase.table(config.SUPABASE_TABLE)
        .select("nome, telefone")
        .eq("ativo", True)
        .limit(limite)
        .execute()
    )

    contatos = resposta.data or []
    logger.info("%d contato(s) encontrado(s).", len(contatos))
    return contatos
