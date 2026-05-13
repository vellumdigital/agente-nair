#!/bin/bash
# Roda a cada 15 min via cron. Para cada evento que comeca em 50-75 min,
# dispara /pre-meeting-brief se ainda nao foi notificado.
set -e
SENT_LOG=/root/agente/pre-meeting-sent.txt
touch "$SENT_LOG"

# Lista eventos das proximas ~2h em JSON
EVENTS_JSON=$(/root/agente/telegram-bridge/venv/bin/python << 'PYEOF'
import json, datetime
from zoneinfo import ZoneInfo
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/calendar', 'https://www.googleapis.com/auth/calendar.events']
TZ = ZoneInfo('America/Sao_Paulo')

c = Credentials.from_authorized_user_file('/root/agente/google/token.json', SCOPES)
svc = build('calendar', 'v3', credentials=c)
now = datetime.datetime.now(TZ)
end = now + datetime.timedelta(hours=2)
events = svc.events().list(
    calendarId='primary',
    timeMin=now.isoformat(),
    timeMax=end.isoformat(),
    singleEvents=True,
    orderBy='startTime',
).execute().get('items', [])

result = []
for e in events:
    s = e['start'].get('dateTime')
    if not s: continue
    start_dt = datetime.datetime.fromisoformat(s).astimezone(TZ)
    minutes_until = int((start_dt - now).total_seconds() / 60)
    result.append({'id': e['id'], 'summary': e.get('summary',''), 'minutes': minutes_until})

print(json.dumps(result))
PYEOF
)

# Para cada evento que comeca em 50-75 min, dispara briefing se ainda nao foi
echo "$EVENTS_JSON" | python3 -c "
import json, sys, subprocess
events = json.loads(sys.stdin.read())
sent = set(open('/root/agente/pre-meeting-sent.txt').read().split())

for e in events:
    if 50 <= e['minutes'] <= 75 and e['id'] not in sent:
        print(f'>>> Disparando brief para: {e[\"summary\"]} ({e[\"minutes\"]}min)')
        # Marca como enviado
        with open('/root/agente/pre-meeting-sent.txt','a') as f: f.write(e['id']+'\n')
        # Dispara
        cmd = ['claude', '-p', f'/pre-meeting-brief {e[\"id\"]}', '--permission-mode', 'acceptEdits']
        result = subprocess.run(cmd, cwd='/root/vault', capture_output=True, text=True, timeout=180)
        if result.stdout.strip():
            subprocess.run(['/root/agente/scripts/send-telegram.sh', result.stdout.strip()])
"
