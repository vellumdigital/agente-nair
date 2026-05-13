#!/usr/bin/env python3
"""Lista projetos do vault com status visual."""
import re
from pathlib import Path

VAULT = Path('/root/vault/Projects')

STATUS_EMOJI = {
    'ativo': '🟢', 'active': '🟢',
    'em-fechamento': '🟡', 'em fechamento': '🟡', 'em-andamento': '🟡',
    'bloqueado': '🔴', 'blocked': '🔴', 'pausado': '🔴',
    'concluido': '✅', 'completed': '✅', 'fechado': '✅', 'done': '✅',
    'archived': '📦', 'arquivado': '📦',
    'prospeccao': '🔵',
}

def progress_bar(done: int, total: int, width: int = 10) -> str:
    if total == 0: return '░' * width
    filled = int(width * done / total)
    return '█' * filled + '░' * (width - filled)

def parse_note(path: Path) -> dict:
    content = path.read_text()
    fm = {}
    if content.startswith('---'):
        end = content.find('---', 3)
        if end > 0:
            for line in content[3:end].splitlines():
                if ':' in line:
                    k, v = line.split(':', 1)
                    fm[k.strip()] = v.strip()
    
    # Conta tarefas (fora do bloco asana se for projeto Asana)
    in_block = False
    tasks_open = []
    tasks_done = []
    for line in content.splitlines():
        if '<!-- asana:start -->' in line: in_block = True; continue
        if '<!-- asana:end -->' in line: in_block = False; continue
        # Limpa marker asana-id e pega texto
        m = re.match(r'^\s*-\s*\[([ xX])\]\s*(.+?)(?:\s*\^asana-id::\w+)?$', line)
        if m:
            status, text = m.groups()
            text = re.sub(r'\s*\^asana-id::\w+\s*$', '', text).strip()
            if status.lower() == 'x':
                tasks_done.append(text)
            else:
                tasks_open.append(text)
    
    # Prefere tasks fora do bloco Asana. Se nao tiver, usa as do bloco (parse de novo so do bloco)
    if not (tasks_open or tasks_done):
        in_block = False
        for line in content.splitlines():
            if '<!-- asana:start -->' in line: in_block = True; continue
            if '<!-- asana:end -->' in line: in_block = False; continue
            if not in_block: continue
            m = re.match(r'^\s*-\s*\[([ xX])\]\s*(.+?)(?:\s*\^asana-id::\w+)?$', line)
            if m:
                status, text = m.groups()
                text = re.sub(r'\s*\^asana-id::\w+\s*$', '', text).strip()
                if status.lower() == 'x':
                    tasks_done.append(text)
                else:
                    tasks_open.append(text)
    
    return {
        'name': path.parent.name,
        'fm': fm,
        'tasks_open': tasks_open,
        'tasks_done': tasks_done,
        'path': path,
    }

def main():
    projects = []
    for f in sorted(VAULT.glob('*/_index.md')):
        try:
            projects.append(parse_note(f))
        except Exception as e:
            pass
    
    if not projects:
        print('Nenhum projeto encontrado.')
        return
    
    actives, archived = [], []
    for p in projects:
        status = p['fm'].get('status', 'ativo').lower()
        if 'arch' in status:
            archived.append(p)
        else:
            actives.append(p)
    
    lines = ['🚀 *PROJETOS ATIVOS*\n']
    for p in actives:
        status = p['fm'].get('status', 'ativo').lower()
        emoji = STATUS_EMOJI.get(status, '⚪')
        client = p['fm'].get('client', '') or p['fm'].get('owner', '')
        client_str = f' _({client})_' if client and client.strip() else ''
        total = len(p['tasks_open']) + len(p['tasks_done'])
        done = len(p['tasks_done'])
        bar = progress_bar(done, total)
        lines.append(f'{emoji} *{p["name"]}*{client_str}')
        lines.append(f'   `{bar}` {done}/{total} tarefas')
        if p['tasks_open']:
            next_action = p['tasks_open'][0][:60]
            lines.append(f'   📅 Próxima: _{next_action}_')
        lines.append('')
    
    if archived:
        lines.append(f'\n📦 *ARQUIVADOS ({len(archived)})*')
        for p in archived:
            lines.append(f'   - {p["name"]}')
    
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
