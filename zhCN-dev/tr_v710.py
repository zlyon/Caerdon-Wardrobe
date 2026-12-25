# -*- coding: utf-8 -*-
"""Caerdon v7.1.0 新增界面文案译文（经 ConfigPanel 的 T() 查表生效）。"""
TR = {
    # —— 武器技能练级 ——
    "Keep the best weapon of %s you have, to train the skill with. Unticked, weapons of %s are judged like any other weapon on this character.\n\nKept for this character only.": "保留你拥有的最好的 %s 武器，用来练这个技能。不勾选时，%s 类武器按本角色其他武器一样判定。\n\n仅对本角色保留。",
    "This character's weapon skills (kept per character). Ticked: a weapon is kept to train it.": "本角色的武器技能（按角色分别保存）。勾选后：保留一件武器用来练技能。",
    "%s's weapon skills (kept per character). Ticked: a weapon is kept to train it.": "%s 的武器技能（按角色分别保存）。勾选后：保留一件武器用来练技能。",
    "The best weapon of the skill in your bags and your bank, while the skill is short of where you stop training it and you wear no weapon of it. Other weapons of the skill are judged as before. An upgrade, a look to learn and a weapon in a gear set keep their own icon. The bank counts as it was when you last had it open. Shown wherever the sellable icon is.": "背包和银行里该技能最好的武器，前提是该技能还没练到你设定的停止等级，且你没有装备该类武器。其他同类武器照常判定。装备升级、待学外观和装备方案里的武器保留各自的图标。银行按你上次打开时的状态计算。在显示可出售图标的地方显示。",
    "Stop training:": "停止练习：",
    'The last points of a weapon skill come slowest, and they come by themselves once you wear a weapon of it that you want. Once the skill is this close to its cap, its weapon is no longer kept: at a cap of 300, "5 points short" stops at 295. The cap rises with your level, and training stops as many points short of it at every level.': "武器技能最后几点练得最慢，装备一件你想要的该类武器后就会自己涨上来。技能离上限只剩这么多点时，就不再保留它的武器：上限 300 时选「差 5 点」就在 295 停。上限随等级提高，每一级都按同样差值提前停止。",
    "At the cap": "练满上限",
    "1 point short": "差 1 点",
    "2 points short": "差 2 点",
    "3 points short": "差 3 点",
    "5 points short": "差 5 点",
    "10 points short": "差 10 点",

    # —— 升级箭头 ——
    "Only on the best one for each slot": "每个部位只标最好的那一件",
    "Of several upgrades for the same slot, only the one you would put on keeps the arrow: the best in your bags, and a piece in your bank only where it beats those. Two rings or two trinkets keep theirs where both are worth wearing. The arrow stays on every piece where the pieces cannot be ranked on one measure: Pawn's verdict without numbers, gear you are not wearing, a weapon weighed together with another.": "同一部位有多件升级时，只有你真正会穿上的那件保留箭头：背包里最好的一件，以及银行里确实胜过它的那件。两枚戒指或两个饰品都值得戴时，各自保留箭头。如果几件无法按同一标准排序，则每件都保留箭头：比如 Pawn 只给结论没给数值、你没穿在身上的装备，或需要与其他武器一并权衡的武器。",
    "Say in its tooltip which piece is better": "在提示里说明哪件更好",
    "Adds a row to the tooltip of an upgrade that has no arrow because another piece is better: that piece, and whether it is in your bags or your bank.": "给那些因有更好的替代件而没显示箭头的升级物品，在提示里加一行：说明是哪一件更好，以及它在背包还是银行。",

    # —— 其他图标 ——
    "A lockbox or a practice lock that has not been unlocked yet.": "尚未打开的宝箱或练习锁。",
    """Shows the sellable icon on a crafting material that none of your toons on this realm keeps for a recipe: no recipe of this toon's takes it, and no recipe that another toon keeps materials for does. Which recipes a toon keeps materials for is chosen per profession on the Toons page.\n\nA spell reagent (Shiny Fish Scales, an Ankh) counts here too while no spell any of your toons has seen takes it. One a class's spell takes is kept by that class's toons and sold by the others, with or without this option.\n\nOnly once the recipes of every profession of every toon are known here, so a material is not marked because a profession was never looked at. Until then this option's row says how many professions it waits for, and this text names them at its end. For each of them, open the profession's window on that toon once with no filter on its list, or choose "Nothing" for it on the Toons page.\n\nNever on an item with a use of its own, one a quest takes, one a recipe can take as an optional reagent, or food kept for a hunter's pet. The addon knows recipes and quests, and nothing else a material may be good for: an item you want to keep all the same gets a rule on the Items page.""": "把可出售图标标在本服没有任何角色为配方保留的制造材料上：本角色的配方用不到它，其他角色保留材料所对应的配方也用不到它。每个角色为哪些配方保留材料，在「角色」页按专业分别设置。\n\n法术材料（闪亮的鱼鳞、甲虫之骸之类）只要你的角色见过的法术都没用到，也算在内。某个职业法术要用的材料，由该职业角色保留、其他角色出售，无论此选项是否开启。\n\n只有当你所有角色的所有专业配方都已记录，才会这样标记，避免因为某个专业没看过而误标。在此之前，该选项那一行会显示还在等几个专业，并在末尾列出专业名。对每个专业，用对应角色打开一次专业窗口且不要筛选配方列表，或在「角色」页把它设为「不选」。\n\n有独自用途的物品、任务需要的物品、配方可能作为可选材料用到的物品，以及给猎人宠物留的食物，一律不标。插件只知道配方和任务，不知道材料还可能有什么别的用处：想留下的物品请在「物品」页加一条规则。",
}
