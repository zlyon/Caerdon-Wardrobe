# -*- coding: utf-8 -*-
"""把 tr_values.py 的 K 编号译文还原成以英文原文为键的 tr_override.py（再加上被自动过滤漏掉的短词）。"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# 被 check_zh/make_todo 单字过滤或忽略规则漏掉、但运行期确实经 T() 显示的短词
MANUAL = {
    # 图标主题名（CaerdonIconThemes.lua 的 LIST）
    "Classic": "经典",
    "Emblem": "徽章",
    "Sticker": "贴纸",
    "Rune": "符文",
    "Neon": "霓虹",
    "Ink": "水墨",
    "Minted": "铸币",
    "Jelly": "果冻",
    # 其它专精开关原因里的 On/Off
    "On": "开启",
    "Off": "关闭",
    # 布局编辑器微调方向与分隔符
    "right": "格向右",
    "left": "格向左",
    "up": "格向上",
    "down": "格向下",
    ", ": "、",
    # 未读专业计数
    "profession": "专业",
    "professions": "专业",
    "  |cff999999(waits for %d %s)|r": "  |cff999999(等待 %d 个%s)|r",
    # 页面小标签与按钮
    "Actions:": "操作：",
    "Marked:": "标记：",
    "Theme:": "主题：",
    "Add": "添加",
    "|cffff8040Not shown now:|r ": "|cffff8040现在不显示：|r ",
}


def main():
    keys = json.load(io.open(os.path.join(HERE, 'todo_keys.json'), encoding='utf-8'))
    ns = {}
    exec(compile(io.open(os.path.join(HERE, 'tr_values.py'), encoding='utf-8').read(),
                 'tr_values.py', 'exec'), ns)
    vals = ns['V']
    out = dict(MANUAL)
    missing = []
    for i, (rel, line, en) in enumerate(keys):
        k = 'K%d' % i
        if k not in vals:
            missing.append(k)
            continue
        out[en] = vals[k]
    path = os.path.join(HERE, 'tr_override.py')
    lines = ['# -*- coding: utf-8 -*-', '"""v7 新增整句译文（由 gen_override.py 从 tr_values.py 生成，勿手改）。"""', 'TR = {']
    for en in sorted(out):
        lines.append('    %r: %r,' % (en, out[en]))
    lines.append('}')
    io.open(path, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print('override entries:', len(out), 'missing:', missing)


if __name__ == '__main__':
    main()
