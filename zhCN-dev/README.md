# Caerdon Wardrobe zhCN 汉化工程（v7.0.1 起）

这个目录是汉化版的“源码”：词典 + 脚手架，随 `zhCN` 分支一起提交。
以后上游发新版，**不用再从零开始**，按下面的增量流程走即可。

## 结构

| 文件 | 作用 |
| --- | --- |
| `../localization/zhCN.lua` | 成品：`ZH` 界面文案表（NS.T 查表）+ `L[...]` 提示行/弹窗/窗口文案 |
| `tr_icons.py` / `tr_config.py` | v7 图标/显示/布局/角色/物品页词典（整句英文 → 中文） |
| `tr_lkeys.py` | 走 `L[...]` 的键的译文 |
| `tr_extra.py` | 通用短词（全选/全不选等） |
| `tr_v710.py` | v7.1.0 新增界面文案（武器技能练级、最佳升级、职业材料/锁箱） |
| `tr_values.py` + `gen_override.py` → `tr_override.py` | v7 新增 112 条整句（按 todo 的 K 编号存，生成完整键覆盖） |
| `build_zh.py` | 合并 基准(`localization/zhCN.lua`) + 上面各词典 → 写回 `localization/zhCN.lua` |
| `check_zh.py` | 扫描运行期 Lua 的可见字面量，列出 `ZH`/`L` 都没覆盖、疑似遗漏的英文（可配 `ignored.txt`） |
| `make_todo.py` | 生成 `todo.txt` / `todo_keys.json`（注意：`tr_override.py` 在场时列表为空） |
| `zhCN_v620.lua` | v6.2.0 词典副本（仅当 `localization/zhCN.lua` 不存在时作基准） |

## 汉化机制（改了什么）

- 上游 `Localization.lua` 的 `L` 表不变；`localization/zhCN.lua` 里新增 `NS.ZH` 与 `NS.T(value)`：
  先查 `ZH`，再查 `L`（`L` 未赋值时原样返回键本身），非 `zhCN` 客户端原样返回。
- 运行期界面文案在调用点包 `T(...)`；句子用 `..` 拼接的，改写为 `string.format(T("整句 %s"), ...)`（`T` 只能查整句）。
- 新分支只影响 zhCN 客户端；英文/德文/俄文完全不受影响。
- 参与匹配/解析的 `L` 键（`Arrange (%d+)`、`Use: ...`、`gateway` 等）保持英文，不要译。

## 上游发新版时的增量步骤

1. `git fetch origin master`，在 `zhCN` 分支上 `git merge origin/master`（或 `git rebase`）。
   冲突大概率在 10 个被包过 `T()` 的文件（`config/Config.lua`、`ConfigPanel.lua`、`Icons.lua`、
   `LayoutEditor.lua`、`Toons.lua`、`Items.lua`、`CaerdonSellWindow.lua`、`CaerdonMailWindow.lua`、
   `CaerdonIconThemes.lua`）和 `CaerdonWardrobe.toc`，按“保留 T() 包装、合入上游新逻辑”解。
2. 在 `zhCN-dev/` 下跑 `python check_zh.py`：输出就是新版里尚未翻译的可见字面量
   （颜色码/正则/调试串等 20 来条是正常的，可用 `ignored.txt` 固化忽略清单）。
3. 把新句子译文直接按整句英文为键写进 `tr_extra.py`（或新建 `tr_v8.py` 并在 `build_zh.py` 的
   `order` 列表里加上它）；占位符 `%s`/`%d`、`*`、`\n`、颜色码必须逐字符一致。
4. `python build_zh.py` 重新生成 `../localization/zhCN.lua`，再跑一次 `check_zh.py` 看有没有漏。
5. 在仓库根目录跑 `python F:\AI\BiaoGe\_tools\lua_syntax_check.py .`，并确认新 `L[...]` 键没有动到匹配键。
6. 提交（`zhCN` 分支）、打 tag、部署到客户端 `E:\World of Warcraft\_forever_\Interface\AddOns\CaerdonWardrobe`
   （只带运行期文件：`*.lua`、`*.xml`、`.toc`、`Bindings.xml`、`LICENSE`、`.pkgmeta`、`config/`、`features/`、
   `libs/`、`localization/`、`art/`、`external/`、`types/`；不带 `tools/`、`docs/`、`CaerdonWardrobe_Tests/`、
   `*.md`、`zhCN-dev/`）、打包 `_release/CaerdonWardrobe-<上游版本>-zhCN.zip`（顶层目录 `CaerdonWardrobe/`）。
