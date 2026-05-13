# 🤖 Vellum — Kit de Implantação de Agente Pessoal

Template completo pra replicar o agente pessoal do Rafael pra outros usuários
(Nair, Marcio, futuros clientes Vellum).

## 📂 Estrutura deste kit

```
vellum-agente-template/
├── README.md                          ← Você está aqui
├── docs/
│   ├── 01-overview.md                 ← O que o agente faz
│   ├── 02-stack.md                    ← Stack técnico completo
│   ├── 03-roteiro-implantacao.md      ← Passo a passo (8 fases)
│   ├── 04-personalizar-claude-md.md   ← Como adaptar pra cada pessoa
│   └── 05-modelo-cobranca.md          ← Tiers se virar produto
├── scripts/
│   ├── proactive-brief.sh
│   ├── proactive-night-review.sh
│   ├── proactive-weekly-review.sh
│   ├── pre-meeting-check.sh
│   ├── send-telegram.sh
│   ├── vault-sync.sh
│   ├── list-projects.py
│   └── pipeline.py
├── configs/
│   ├── settings.json.template         ← Permissões Claude Code
│   ├── env.example                    ← Variáveis de ambiente
│   └── crontab.example                ← Agendamentos
└── templates/
    ├── CLAUDE.md.template             ← Cérebro do agente
    ├── Daily.md                       ← Template daily note
    ├── Projeto.md
    ├── Cliente.md
    ├── Reuniao.md
    ├── Ideia.md
    ├── Estudo.md
    └── subagents/                     ← 4 subagents prontos
```

## 🚀 Como usar

1. Leia `docs/01-overview.md` pra entender o produto
2. Leia `docs/02-stack.md` pra ver custos e dependências
3. Siga `docs/03-roteiro-implantacao.md` passo a passo
4. Use `docs/04-personalizar-claude-md.md` pra adaptar contexto

## 🎯 Pra quem é

- Diretores do Grupo Margutti (Nair, Marcio)
- Sócios e parceiros que pediram demo
- Futuros clientes Vellum (produto SaaS)

## ⏱️ Tempo de implantação

- **Setup técnico**: 2-3 horas
- **Personalização CLAUDE.md**: 1-2 horas
- **Onboarding usuário**: 30 min
- **Total**: meio dia por agente

