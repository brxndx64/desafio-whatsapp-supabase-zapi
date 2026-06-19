# Envio de mensagens WhatsApp — Supabase + Z-API

Lê contatos cadastrados no **Supabase** e envia, via **Z-API**, a mensagem:

> Olá, `<nome_contato>` tudo bem com você?

Para até 3 contatos (ou menos, se a tabela tiver menos).

## Tecnologias

- Python 3.10+
- [Supabase](https://supabase.com) (banco de dados — plano gratuito)
- [Z-API](https://z-api.io) (envio de WhatsApp — plano gratuito)

## Estrutura

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Orquestra o fluxo: busca contatos → monta mensagem → envia |
| `config.py` | Carrega e valida as variáveis de ambiente (`.env`) |
| `supabase_client.py` | Lê os contatos no Supabase |
| `zapi_client.py` | Envia a mensagem de texto pela Z-API |
| `schema.sql` | Script para criar a tabela `contatos` |

## 1. Tabela no Supabase

No painel do Supabase: **SQL Editor → New query**, cole o conteúdo de
[`schema.sql`](schema.sql) e clique em **Run**. Isso cria a tabela `contatos`:

| coluna | tipo | descrição |
|---|---|---|
| `id` | bigint | chave primária (auto) |
| `nome` | text | nome do contato (usado na mensagem) |
| `telefone` | text | número no formato internacional, ex: `5511999999999` |
| `ativo` | boolean | só envia para contatos `ativo = true` |
| `criado_em` | timestamptz | data de criação (auto) |

> Troque os números de exemplo pelos seus números reais de teste.

## 2. Variáveis de ambiente (`.env`)

Copie o exemplo e preencha:

```bash
cp .env.example .env
```

| Variável | Onde encontrar |
|---|---|
| `SUPABASE_URL` | Supabase → Project Settings → API → Project URL |
| `SUPABASE_KEY` | Supabase → Project Settings → API → `anon` public key |
| `SUPABASE_TABLE` | Nome da tabela (padrão: `contatos`) |
| `ZAPI_INSTANCE_ID` | Z-API → sua instância → ID |
| `ZAPI_INSTANCE_TOKEN` | Z-API → sua instância → Token |
| `ZAPI_CLIENT_TOKEN` | Z-API → Security → Account Token |
| `MAX_CONTATOS` | Máximo de contatos por execução (padrão: `3`) |

> ⚠️ O `.env` está no `.gitignore` e **não** deve ser commitado.
> Antes de rodar, conecte o WhatsApp na instância da Z-API (leitura do QR Code).

## 3. Como rodar

```bash
# 1. Crie e ative um ambiente virtual (opcional, recomendado)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute
python main.py
```

Saída esperada:

```
10:00:00 [INFO] Buscando ate 3 contatos na tabela 'contatos'...
10:00:01 [INFO] 3 contato(s) encontrado(s).
10:00:01 [INFO] Enviando para Maria (5511999999991)...
10:00:02 [INFO] Mensagem aceita pela Z-API para 5511999999991.
...
10:00:04 [INFO] Resumo: 3 de 3 mensagem(ns) enviada(s) com sucesso.
```

## Boas práticas adotadas

- **Segredos no `.env`** (nunca no código) e ignorados pelo Git.
- **Validação das variáveis** na inicialização (`config.py`) — falha cedo e com mensagem clara.
- **Logs** com horário em cada etapa.
- **Tratamento de erros**: falha no envio de um contato não interrompe os demais; código de saída indica sucesso/falha.
- **Código modular**: cada arquivo tem uma responsabilidade.
