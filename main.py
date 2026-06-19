"""

fluxo:
  1. le contatos cadastrados no Supabase
  2. para cada contato, monta a mensagem personalizada
  3. envia a mensagem via Z-API
  4. mostra um resumo de quantos foram enviados com sucesso
"""
import logging
import sys

import config
import supabase_client
import zapi_client


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)


MODELO_MENSAGEM = "Olá, {nome_contato} tudo bem com você?"


def main() -> int:
    contatos = supabase_client.buscar_contatos(limite=config.MAX_CONTATOS)

    if not contatos:
        logger.warning("Nenhum contato encontrado. Verifique a tabela no Supabase.")
        return 1

    enviados = 0
    for contato in contatos:
        nome = (contato.get("nome") or "").strip()
        telefone = (contato.get("telefone") or "").strip()

        
        if not nome or not telefone:
            logger.warning("Contato ignorado (nome ou telefone vazio): %s", contato)
            continue

        mensagem = MODELO_MENSAGEM.format(nome_contato=nome)
        logger.info("Enviando para %s (%s)...", nome, telefone)

        if zapi_client.enviar_mensagem(telefone, mensagem):
            enviados += 1

    logger.info("Resumo: %d de %d mensagem(ns) enviada(s) com sucesso.", enviados, len(contatos))
    # Codigo de saida 0 = tudo certo; 1 = nada foi enviado
    return 0 if enviados > 0 else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as erro:  # erro de configuracao/conexao nao tratado
        logger.critical("Erro inesperado: %s", erro)
        sys.exit(1)
