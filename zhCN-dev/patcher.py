# -*- coding: utf-8 -*-
"""精确替换工具：每处 old 必须正好出现 expected 次，否则报错不写文件。"""
import io, sys

def apply(path, pairs):
    with io.open(path, 'r', encoding='utf-8', newline='') as f:
        text = f.read()
    lf = text.replace('\r\n', '\n')
    for item in pairs:
        old, new = item[0], item[1]
        expected = item[2] if len(item) > 2 else 1
        count = lf.count(old)
        if count != expected:
            raise SystemExit('FAIL %s: expected %d, got %d for:\n%s' % (path, expected, count, old[:300]))
        lf = lf.replace(old, new)
    with io.open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(lf.replace('\n', '\r\n'))
    print('patched', path, len(pairs))
