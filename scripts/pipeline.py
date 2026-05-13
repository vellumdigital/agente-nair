#!/usr/bin/env python3
"""Pipeline CRM visual."""
import re
from pathlib import Path

VAULT = Path('/root/vault/Projects')

STAGES = [
    ('prospeccao', '🔵', 'Prospeccao'),
    ('qualificado', '🟣', 'Qualificado'),
    ('diagnostico', '🟡', 'Diagnostico'),
    ('proposta', '🟠', 'Proposta enviada'),
    ('fechado', '🟢', 'Fechado'),
    ('ativo', '🟢', 'Ativo'),
    ('em-fechamento', '🟠', 'Em fechamento'),
    ('perdido', '❌', 'Perdido'),
    ('archived', '📦', 'Arquivado'),
]

def parse_fm(content):
    fm = {}
    if content.startswith('---'):
        end = content.find('---', 3)
        if end > 0:
            for line in content[3:end].splitlines():
                if ':' in line:
                    k, v = line.split(':', 1)
                    fm[k.strip()] = v.strip()
    return fm

def fmt_money(v):
    try: n = int(float(v))
    except: n = 0
    if n == 0: return ''
    if n >= 1000:
        return f'R$ {n//1000}k'
    return f'R$ {n}'

projects = []
for f in sorted(VAULT.glob('*/_index.md')):
    try:
        c = f.read_text()
        fm = parse_fm(c)
        status = fm.get('status', 'prospeccao').lower()
        # Pula arquivados na visao pipeline
        if 'arch' in status: continue
        projects.append({
            'name': f.parent.name,
            'status': status,
            'setup': fm.get('deal_size_setup', '0'),
            'recorr': fm.get('deal_size_recorrente', '0'),
            'client': fm.get('client', ''),
            'fonte': fm.get('fonte', ''),
            'last': fm.get('ultima_interacao', ''),
        })
    except: pass

# Agrupa por etapa
by_stage = {}
for p in projects:
    key = p['status']
    by_stage.setdefault(key, []).append(p)

# Output
lines = ['🎯 *PIPELINE VELLUM*\n']

total_setup = 0
total_recorr = 0
for stage_key, emoji, stage_name in STAGES:
    if stage_key not in by_stage: continue
    items = by_stage[stage_key]
    stage_setup = sum(int(float(x['setup'])) for x in items if x['setup'].replace('.','').replace('-','').isdigit())
    stage_recorr = sum(int(float(x['recorr'])) for x in items if x['recorr'].replace('.','').replace('-','').isdigit())
    
    setup_str = f' \\| Setup: {fmt_money(stage_setup)}' if stage_setup else ''
    recorr_str = f' \\| MRR: {fmt_money(stage_recorr)}' if stage_recorr else ''
    
    lines.append(f'{emoji} *{stage_name}* ({len(items)}){setup_str}{recorr_str}')
    for p in items:
        money = ''
        if p['setup'] and p['setup'] != '0':
            money = f' — {fmt_money(p["setup"])} setup'
        if p['recorr'] and p['recorr'] != '0':
            money += f' + {fmt_money(p["recorr"])}/mes'
        lines.append(f'  · {p["name"]}{money}')
        if stage_key not in ('fechado', 'ativo'): 
            total_setup += int(float(p['setup'])) if p['setup'].replace('.','').replace('-','').isdigit() else 0
            total_recorr += int(float(p['recorr'])) if p['recorr'].replace('.','').replace('-','').isdigit() else 0
    lines.append('')

if total_setup or total_recorr:
    recorr_extra = f' + {fmt_money(total_recorr)}/mes recorrente' if total_recorr else ''
    lines.append(f'💰 *No funil:* {fmt_money(total_setup)} setup{recorr_extra}')

if not projects:
    lines = ['🎯 *PIPELINE VELLUM*', '_(nenhum projeto no funil)_']

print('\n'.join(lines))
