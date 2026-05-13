#!/bin/bash
# Weekly review proativo - executa /weekly-review e envia pro Telegram
set -e
LOG=/root/agente/scripts/proactive.log

echo "--- $(date) WEEKLY REVIEW ---" >> $LOG

cd /root/vault
RESPONSE=$(claude -p '/weekly-review' --permission-mode acceptEdits 2>&1)

if [ -n "$RESPONSE" ]; then
  /root/agente/scripts/send-telegram.sh "$RESPONSE"
  echo "$RESPONSE" >> $LOG
fi
