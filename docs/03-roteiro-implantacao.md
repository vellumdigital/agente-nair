# 🚀 Roteiro de Implantação (8 fases)

## Fase 1: Infra (30 min)
1. SSH na VPS
2. `mkdir -p /root/agente-NOME/{vault,telegram-bridge,google,asana,scripts,fireflies}`
3. Copiar scripts de `kit/scripts/` para `/root/agente-NOME/scripts/`
4. Editar paths nos scripts (substituir `agente-rafael` por `agente-NOME`)

## Fase 2: Claude Code (15 min)
1. `cd /root/agente-NOME/vault`
2. `claude` (interativo)
3. Login OAuth (URL → browser → autorizar)
4. Verificar `claude --version`

## Fase 3: Bot Telegram (10 min)
1. Diretor cria bot via @BotFather no Telegram
2. Pega token
3. Copia `kit/configs/env.example` → `/root/agente-NOME/telegram-bridge/.env`
4. Preenche TELEGRAM_BOT_TOKEN e ALLOWED_USER_ID (após /id)
5. Cria systemd service `telegram-bridge-NOME.service`
6. `systemctl enable --now telegram-bridge-NOME`

## Fase 4: Google OAuth (20 min)
1. Diretor adicionado como test_user no Google Cloud Console
2. Gerar URL OAuth com login_hint
3. Autoriza no browser
4. Trocar code por refresh_token
5. Salvar `/root/agente-NOME/google/token.json` (chmod 600)
6. Testar `cal-today today` e `gmail-recent`

## Fase 5: Asana (15 min)
1. Diretor cria conta Asana (se ainda não tiver)
2. Gera Personal Access Token
3. Preenche `/root/agente-NOME/asana/.env`
4. Roda sync inicial

## Fase 6: Vault e CLAUDE.md (30-60 min) ⚡ MAIS IMPORTANTE
1. Estruturar pastas PARA (Daily, Inbox, Projects, Areas, Resources, Archive)
2. Copiar templates de `kit/templates/` → `/root/agente-NOME/vault/Templates/`
3. **Personalizar CLAUDE.md** (ver docs/04-personalizar-claude-md.md)
4. Copiar 4 subagents → `vault/.claude/agents/`
5. Copiar slash commands → `vault/.claude/commands/`
6. Inicializar git + GitHub privado

## Fase 7: Cron jobs (10 min)
1. Copiar `kit/configs/crontab.example` como referência
2. Editar paths
3. `crontab -e` e adicionar entradas

## Fase 8: Obsidian app cliente (5 min)
1. Diretor instala Obsidian no Mac/PC
2. Clone do repo GitHub privado
3. Configurar plugin Obsidian Git (já vem nos templates)
4. Pronto pra usar

## Onboarding (30 min com o diretor)
- Mostrar como mandar mensagem no Telegram
- Comandos /brief /daily /projetos /reset
- Como adicionar tarefa via texto natural
- Como receber rascunhos de e-mail
