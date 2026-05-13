#!/bin/bash
# Brief matinal proativo - executa /brief e envia pro Telegram
set -e
LOG=/root/agente/scripts/proactive.log

echo "--- $(date) BRIEF MATINAL ---" >> $LOG

cd /root/vault
RESPONSE=$(claude -p '/brief' --permission-mode acceptEdits 2>&1)

if [ -n "$RESPONSE" ]; then
  /root/agente/scripts/send-telegram.sh "$RESPONSE"
  echo "$RESPONSE" >> $LOG
else
  echo "(sem resposta)" >> $LOG
fi
