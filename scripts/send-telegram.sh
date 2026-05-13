#!/bin/bash
# Envia mensagem para o Telegram do Rafael (via bot existente).
# Uso: send-telegram.sh "texto"

set -e
source /root/agente/telegram-bridge/.env

TEXT="$1"
[ -z "$TEXT" ] && exit 0

# Telegram limita 4096 chars por mensagem
echo "$TEXT" | fold -s -w 4000 | while IFS= read -r chunk; do
  curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
    -d "chat_id=${ALLOWED_USER_ID}" \
    -d "text=$chunk" \
    -d "parse_mode=Markdown" \
    -o /dev/null
done
