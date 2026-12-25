# -*- coding: utf-8 -*-
"""统计运行期文件里的字面量（已做相邻字面量 .. 折叠），找出尚未进入 ZH 的可见文案。"""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import loadv6, build_zh

ROOT = os.path.dirname(HERE)

FILES = [
    'config/Config.lua', 'config/ConfigPanel.lua', 'config/Icons.lua', 'config/LayoutEditor.lua',
    'config/Display.lua', 'config/Toons.lua', 'config/Items.lua',
    'CaerdonSellWindow.lua', 'CaerdonMailWindow.lua', 'CaerdonIconThemes.lua',
    'config/Items.lua', 'config/Config.lua',
]

ESCAPES = {'n': '\n', 't': '\t', 'r': '\r', '\\': '\\', '"': '"', "'": "'", 'a': '\a', 'b': '\b', 'f': '\f', 'v': '\v'}


def scan_strings(text):
    """返回 (tokens, other) tokens: list of (start, end, value). 跳过注释与长字符串。"""
    toks = []
    i = 0; n = len(text)
    while i < n:
        c = text[i]
        if c == '-' and i + 1 < n and text[i+1] == '-':
            m = re.match(r'--\[(=*)\[', text[i:])
            if m:
                close = ']' + m.group(1) + ']'
                j = text.find(close, i + m.end())
                i = (j + len(close)) if j >= 0 else n
            else:
                j = text.find('\n', i)
                i = n if j < 0 else j
            continue
        if c == '[':
            m = re.match(r'\[(=*)\[', text[i:])
            if m:
                close = ']' + m.group(1) + ']'
                j = text.find(close, i + m.end())
                end = (j + len(close)) if j >= 0 else n
                body = text[i + m.end(): j if j >= 0 else n]
                if body.startswith('\n'):
                    body = body[1:]
                toks.append((i, end, body))
                i = end
                continue
        if c in '"\'':
            q = c; j = i + 1; buf = []
            while j < n:
                d = text[j]
                if d == '\\' and j + 1 < n:
                    nxt = text[j+1]
                    if nxt.isdigit():
                        m = re.match(r'\d{1,3}', text[j+1:])
                        buf.append(chr(int(m.group(0))))
                        j += 1 + len(m.group(0)); continue
                    buf.append(ESCAPES.get(nxt, nxt)); j += 2; continue
                if d == q: break
                if d == '\n': break
                buf.append(d); j += 1
            toks.append((i, j + 1, ''.join(buf)))
            i = j + 1
            continue
        i += 1
    return toks


def folded_literals(path):
    text = io.open(path, 'r', encoding='utf-8', newline='').read().replace('\r\n', '\n')
    toks = scan_strings(text)
    out = []
    idx = 0
    while idx < len(toks):
        start, end, val = toks[idx]
        chain = val
        j = idx
        while j + 1 < len(toks):
            nstart, nend, nval = toks[j + 1]
            between = text[end:nstart]
            if re.fullmatch(r'\s*\.\.\s*', between):
                chain += nval
                end = nend
                j += 1
            else:
                break
        line = text.count('\n', 0, start) + 1
        out.append((line, chain))
        idx = j + 1
    return out


def looks_candidate(s):
    if not s or len(s) < 2:
        return False
    if '\\' in s or s.startswith('Interface') or 'Soundkit' in s or s.startswith('|T') or s.startswith('|A'):
        return False
    if s.startswith('http'):
        return False
    if not re.search(r'[A-Za-z]{2}', s):
        return False
    if 'function' in s or '==' in s or '~=' in s:
        return False
    if re.fullmatch(r'[a-z0-9_.\-]+', s):
        return False
    if re.fullmatch(r'[\w%d%%\s,.:/\-]+', s) and ' ' not in s:
        return False
    return True


def main():
    v6zh, v6lk = loadv6.load_v6()
    zh = dict(v6zh)
    for name in ('tr_icons', 'tr_config', 'tr_extra', 'tr_override', 'tr_v710'):
        zh.update(build_zh.load_mod(name))
    lkeys = dict(v6lk)
    lkeys.update(build_zh.load_mod('tr_lkeys'))
    files = []
    for rel in FILES:
        if rel not in files:
            files.append(rel)
    ignored = set()
    ig = os.path.join(HERE, 'ignored.txt')
    if os.path.exists(ig):
        for line in io.open(ig, encoding='utf-8'):
            line = line.strip()
            if line and not line.startswith('#'):
                ignored.add(line)
    missing = []
    seen = set()
    for rel in files:
        for line, s in folded_literals(os.path.join(ROOT, rel)):
            if s in seen:
                continue
            if not looks_candidate(s):
                continue
            if s in zh or s in lkeys or s in ignored:
                continue
            seen.add(s)
            missing.append((rel, line, s))
    print('missing:', len(missing))
    for rel, line, s in missing:
        print('%s:%d  %r' % (rel, line, s))


if __name__ == '__main__':
    main()
