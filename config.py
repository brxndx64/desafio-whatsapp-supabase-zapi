
import os
from dotenv import load_dotenv


load_dotenv()

def _obrigatoria(nome: str) -> str:
    
    valor = os.getenv(nome)
    if not valor:
        raise RuntimeError(
            f"Variavel de ambiente '{nome}' nao definida. "
            f"Copie o .env.example para .env e preencha os valores."
        )
    return valor


SUPABASE_URL = _obrigatoria("SUPABASE_URL")
SUPABASE_KEY = _obrigatoria("SUPABASE_KEY")
SUPABASE_TABLE = os.getenv("SUPABASE_TABLE", "contatos")

ZAPI_INSTANCE_ID = _obrigatoria("ZAPI_INSTANCE_ID")
ZAPI_INSTANCE_TOKEN = _obrigatoria("ZAPI_INSTANCE_TOKEN")
ZAPI_CLIENT_TOKEN = _obrigatoria("ZAPI_CLIENT_TOKEN")

MAX_CONTATOS = int(os.getenv("MAX_CONTATOS", "3"))
