# Bot Genérico - Noronha Automations (MVP de apresentação)

Este projeto é um **MVP de demonstração** de um bot genérico para capturar leads e responder mensagens — ideal para apresentações e testes locais.

## O que inclui
- Servidor Flask com endpoint `/webhook` (simula o webhook do WhatsApp Cloud API).
- Demo UI em `/` para enviar mensagens simuladas.
- Admin simples em `/admin` para visualizar leads salvos.
- Persistência em SQLite (`bot_data.db`).

## Como rodar (local)
1. Crie um ambiente virtual (recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\\Scripts\\activate    # Windows
   ```
2. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode a aplicação:
   ```bash
   python app.py
   ```
4. Abra no navegador:
   - Demo: http://127.0.0.1:5000/
   - Admin: http://127.0.0.1:5000/admin

## Simulando um webhook real
Use `ngrok` para expor seu servidor local e aponte o webhook da WhatsApp Cloud API (ou ferramenta similar)
para `https://<seu-ngrok>.ngrok.io/webhook`.

## Observações
- Em produção, substitua os pontos de simulação por chamadas reais para a API do WhatsApp (envio de mensagens)
  e autenticação/tokens seguros.
- O código é intencionalmente simples para facilitar demonstração e personalização rápida.
