# Assistente Executivo Digital — Servidor de Integração

Servidor intermediário que recebe comandos do Claude e os encaminha ao n8n → Google Sheets.

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Health check |
| POST | `/append` | Insere nova linha no Sheets |
| POST | `/update` | Atualiza status de uma linha |

## Variáveis de ambiente (configurar no Railway)

| Variável | Valor |
|----------|-------|
| `N8N_WEBHOOK_APPEND` | URL do webhook n8n para append |
| `N8N_WEBHOOK_UPDATE` | URL do webhook n8n para update |
| `API_KEY` | Chave secreta para autenticação |

## Deploy no Railway

1. Faça upload deste projeto no GitHub
2. No Railway: New Project → Deploy from GitHub
3. Configure as variáveis de ambiente acima
4. Railway gera a URL pública automaticamente
