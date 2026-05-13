#!/bin/bash
# Auto-commit + push do vault Obsidian
# Roda via cron a cada 2 min - so faz algo se ha mudancas
set -e
cd /root/vault

# Pull primeiro pra evitar conflitos
git pull --quiet --rebase origin main 2>/dev/null || true

# Verifica se ha mudancas
if [ -z "$(git status --porcelain)" ]; then
  exit 0
fi

# Commita e empurra
git add -A
git commit -q -m "vault: auto-sync $(date +'%Y-%m-%d %H:%M')"
git push --quiet origin main 2>&1
