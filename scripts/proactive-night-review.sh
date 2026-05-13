#!/bin/bash
# Revisao noturna proativa
set -e
LOG=/root/agente/scripts/proactive.log

echo "--- $(date) REVISAO NOTURNA ---" >> $LOG

cd /root/vault
PROMPT="Eh fim de dia (22h). Inicia uma revisao noturna conduzindo as 5 perguntas com o usuario via Telegram. Manda primeira mensagem perguntando como foi o dia de 1 a 10. Cria/atualiza a daily note de hoje em Daily/YYYY-MM-DD.md com as respostas conforme o usuario responder. Use o subagent productivity-manager."
RESPONSE=$(claude -p "$PROMPT" --permission-mode acceptEdits 2>&1)

if [ -n "$RESPONSE" ]; then
  /root/agente/scripts/send-telegram.sh "🌙 $RESPONSE"
  echo "$RESPONSE" >> $LOG
fi
