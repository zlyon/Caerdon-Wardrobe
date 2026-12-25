# Caerdon Wardrobe 中文版

魔兽世界「泰坦时光服」与正式服通用的物品标记插件汉化版：在背包、银行、拍卖行、商人、公会银行、拾取窗口等界面上标记未学外观、配方、宠物、坐骑、玩具、装备升级、任务物品，以及可放心出售或邮寄给小号的物品。

本仓库跟踪上游 [Caerdon/CaerdonWardrobe](https://github.com/Caerdon/CaerdonWardrobe) 的版本更新，在**已有汉化版的基础上做增量汉化**，并通过 GitHub Actions 自动发布到新手盒子（插件 ID 42455「Caerdon Wardrobe 中文版」）。

## 当前版本

- **7.1.0-zhCN**（上游 v7.1.0），新手盒子适配 1.60.1（泰坦时光服）
- 汉化词典：`CaerdonWardrobe/localization/zhCN.lua`（`ZH` 609 条 + `L` 221 条）
- 中文界面说明：`## Notes-zhCN`；输入 `/caerdon` 打开设置

## 目录结构

| 路径 | 说明 |
| --- | --- |
| `CaerdonWardrobe/` | 插件本体（运行期文件，打包上传的内容） |
| `ncc.json` | 新手盒子创作者中心 CLI 关联配置 |
| `CHANGELOG.md` | 当前版本发版通知 |
| `.nccignore` | 打包忽略规则，确保只上传插件本体 |
| `.github/workflows/release.yml` | 打 tag 后自动发布新手盒子与 GitHub Release |

## 汉化机制与增量流程

上游 7.x 的界面文案经 `T()` 查表，词典集中在 `CaerdonWardrobe/localization/zhCN.lua`：

- `ZH` 表按整句英文索引，覆盖设置面板、售卖/邮寄窗口、物品规则与提示文案；
- `L["..."] = "..."` 覆盖提示行、弹窗、窗口标题与升级对比标签；
- 参与匹配/解析的键（如 `Arrange (%d+)`、`Use: ...`、`gateway` 等）保持英文；
- 非 `zhCN` 客户端原样返回英文，不受影响。

**「增量汉化」指的是在上一版汉化成果上累加，而不是从英文原版重新汉化。** 每次上游发新版本时：

1. 以**上一版汉化版**（如 `7.0.1-zhCN`）为 ours、上游旧版（如 `v7.0.1`）为 base、上游新版（如 `v7.1.0`）为 theirs 做三方合并；
2. 完整保留此前全部汉化译文与 `T()` 包装，只合入上游代码改动与新增文件；
3. 仅针对上游新增或改动的文案补译，扩充 `ZH` / `L` 词典并做遗漏与语法检查；
4. 打 `CaerdonWardrobe-<版本>-zhCN` tag，由 GitHub Actions 发布纯插件包到新手盒子。

## 安装

将 `CaerdonWardrobe` 文件夹放入 `Interface/AddOns/`，或直接从新手盒子搜索「Caerdon Wardrobe 中文版」安装。
