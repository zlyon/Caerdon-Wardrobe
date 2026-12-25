# -*- coding: utf-8 -*-
"""生成待翻译键清单（JSON + 可读列表），避免手抄英文长句出错。"""
import io, os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_zh

IGNORE_PATTERNS = [
    r'^\|cff', r'^\|cffffd100', r'^Cmd\+C$', r'^Ctrl\+C$', r'^\^%s', r'^the saved settings', r"^the settings window's",
    r'^, this toon', r'^%s, and %d more$', r'^GetTitle not implemented$', r'^Daylight UI$', r'^layout editor$',
    r'^\|cffffd100%1\|r$', r'^Icon\.Theme = $', r'^\|cffffd000', r'^as it is$', r'^%s  \|cff808080',
    r'^\|cffffd100Caerdon Wardrobe', r'^Caerdon Wardrobe:$',
]

def is_ignored(s):
    for p in IGNORE_PATTERNS:
        if re.search(p, s):
            return True
    return False

def collect():
    zh, lk = check_zh.loadv6.load_v6()
    zh = dict(zh)
    for name in ('tr_icons', 'tr_config', 'tr_extra', 'tr_override'):
        zh.update(check_zh.build_zh.load_mod(name))
    lk = dict(lk)
    lk.update(check_zh.build_zh.load_mod('tr_lkeys'))
    keys = []
    seen = set()
    for rel in check_zh.FILES:
        for line, s in check_zh.folded_literals(os.path.join(check_zh.ROOT, rel)):
            if s in seen or not check_zh.looks_candidate(s):
                continue
            if s in zh or s in lk or is_ignored(s):
                continue
            seen.add(s)
            keys.append([rel, line, s])
    return keys

if __name__ == '__main__':
    keys = collect()
    vals_path = os.path.join(HERE, 'tr_values.py')
    vals = {}
    if os.path.exists(vals_path):
        ns = {}
        exec(compile(io.open(vals_path, encoding='utf-8').read(), vals_path, 'exec'), ns)
        vals = ns['V']
    out = []
    out.append(j.replace('\r', '') for j in [])
    lines = []
    for i, (rel, line, s) in enumerate(keys):
        k = 'K%d' % i
        v = vals.get(k)
        lines.append('[%s] %s:%d' % (k, rel, line))
        lines.append('  EN: ' + json.dumps(s, ensure_ascii=False))
        if v is not None:
            lines.append('  ZH: ' + json.dumps(v, ensure_ascii=False))
        lines.append('')
    io.open(os.path.join(HERE, 'todo.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    json.dump(keys, io.open(os.path.join(HERE, 'todo_keys.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    done = sum(1 for i in range(len(keys)) if ('K%d' % i) in vals)
    print('total', len(keys), 'translated', done)
