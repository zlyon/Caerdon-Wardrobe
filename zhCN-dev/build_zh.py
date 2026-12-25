# -*- coding: utf-8 -*-
"""汇总 v6 词典 + v7 新增译文，生成 localization/zhCN.lua。"""
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import loadv6

OUT = os.path.join(os.path.dirname(HERE), 'localization', 'zhCN.lua')


def load_mod(name):
    if os.path.exists(os.path.join(HERE, name + '.py')):
        return dict(loadv6.load_dict_py(os.path.join(HERE, name + '.py')))
    return {}


def q(s):
    b = []
    for ch in s:
        if ch == '\\':
            b.append('\\\\')
        elif ch == '"':
            b.append('\\"')
        elif ch == '\n':
            b.append('\\n')
        elif ch == '\r':
            b.append('\\r')
        elif ch == '\t':
            b.append('\\t')
        else:
            b.append(ch)
    return '"' + ''.join(b) + '"'


def build():
    v6zh, v6lk = loadv6.load_v6()
    zh = dict(v6zh)
    order = ['tr_icons', 'tr_config', 'tr_extra']
    for name in order:
        d = load_mod(name)
        zh.update(d)
    overrides = load_mod('tr_override')
    zh.update(overrides)
    zh.update(load_mod('tr_v710'))

    lkeys = dict(v6lk)
    tl = load_mod('tr_lkeys')
    conflict = []
    for k, v in tl.items():
        if k in lkeys and lkeys[k] != v:
            conflict.append((k, lkeys[k], v))
    # 新译文优先（v7 文案有改动）
    lkeys.update(tl)

    lines = []
    lines.append('-- zhCN 汉化：设置界面（图标/显示/布局/角色/物品页）、售卖/邮寄窗口、物品规则与提示文案。')
    lines.append('-- 界面文字经 NS.T 查表（未命中返回英文原文），走 L[] 的键在下方赋值；非 zhCN 客户端完全不受影响。')
    lines.append('local ADDON_NAME, NS = ...')
    lines.append('local L = NS.L')
    lines.append('local LOCALE = GetLocale()')
    lines.append('')
    lines.append('local ZH = {')
    for k in sorted(zh.keys()):
        lines.append('    [%s] = %s,' % (q(k), q(zh[k])))
    lines.append('}')
    lines.append('')
    lines.append('NS.ZH = ZH')
    lines.append('')
    lines.append('-- 界面文字翻译入口：先查 ZH，再查 L（L 未赋值时原样返回键本身）。非 zhCN 客户端原样返回。')
    lines.append('function NS.T(value)')
    lines.append('    if type(value) ~= "string" or LOCALE ~= "zhCN" then')
    lines.append('        return value')
    lines.append('    end')
    lines.append('    return ZH[value] or L[value]')
    lines.append('end')
    lines.append('')
    lines.append('if LOCALE ~= "zhCN" then')
    lines.append('    return')
    lines.append('end')
    lines.append('')
    lines.append('-- 走 L[] 的键（提示行、弹窗、托盘菜单、窗口文案）。参与匹配/解析的键保持英文，不在此表。')
    for k in sorted(lkeys.keys()):
        lines.append('L[%s] = %s' % (q(k), q(lkeys[k])))
    lines.append('')
    text = '\n'.join(lines)
    with io.open(OUT, 'w', encoding='utf-8', newline='') as f:
        f.write(text.replace('\n', '\r\n'))
    print('ZH: %d (v6 %d), L: %d (v6 %d), conflicts: %d' % (len(zh), len(v6zh), len(lkeys), len(v6lk), len(conflict)))
    for c in conflict[:20]:
        print('  conflict:', repr(c[0]), '| v6:', c[1][:40], '| new:', c[2][:40])


if __name__ == '__main__':
    build()
