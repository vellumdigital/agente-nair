# 🏗️ Stack Tecnológico

## Infraestrutura
- **VPS**: Ubuntu 22.04 LTS (2 vCPU, 4GB+ RAM)
- **Provedor**: HostGator / Hetzner / DigitalOcean
- **Acesso**: SSH só com chave (porta não-padrão)

## Runtime
- **Node.js 20 LTS** (Claude Code precisa)
- **Python 3.10+** (bridge, scripts, libs)
- **Python 3.12+** (Basic Memory MCP)

## Agente
- **Claude Code 2.x** (CLI da Anthropic)
- **Modelo**: Sonnet 4.6 (recomendado) ou Opus 4.7
- **Autenticação**: OAuth com conta Claude Pro/Max

## Bot Telegram
- **python-telegram-bot 21+**
- **httpx** (chamadas API)
- **systemd service** (auto-restart)

## APIs externas
- **OpenAI Whisper** ($0.006/min — transcrição de áudio)
- **Google Calendar API** (gratuito)
- **Gmail API** (gratuito)
- **Asana API** (PAT pessoal, sem custo)
- **Fireflies API** (via MCP claude.ai, gratuito)

## Storage
- **Vault Obsidian**: pasta de arquivos `.md`
- **Git**: versionamento local
- **GitHub privado**: backup e sync (gratuito)

## MCP servers ativos
- Basic Memory (memória estruturada)
- Asana (oficial claude.ai)
- Gmail (oficial)
- Fireflies (oficial)
- Notion (oficial, opcional)

## Cliente final
- **Obsidian** (Mac/Windows/Linux) com plugins:
  - Obsidian Git (sync)
  - Templater (templates dinâmicos)
  - Dataview (queries)
  - Calendar
  - Periodic Notes
  - Tasks
  - QuickAdd
  - Smart Connections

## 💰 Custos por agente

| Item | Custo mensal |
|---|---|
| Claude Pro | $20 (~45 msg/5h) |
| Claude Max 5x | $100 (~225 msg/5h) |
| OpenAI Whisper | ~$1-5 dependendo do uso |
| VPS (compartilhada) | ~R$ 40 dividido entre agentes |
| Asana / Google / GitHub | $0 |
| **Mínimo** | **~$25/mês** |
| **Recomendado (uso intenso)** | **~$110/mês** |
