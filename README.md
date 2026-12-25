# Caerdon Wardrobe 中文版

魔兽世界「泰坦时光服」与正式服通用的物品标记插件汉化版：在背包、银行、拍卖行、商人、公会银行、拾取窗口等界面上标记未学外观、配方、宠物、坐骑、玩具、装备升级、任务物品，以及可放心出售或邮寄给小号的物品。

本仓库是 [Caerdon/CaerdonWardrobe](https://github.com/Caerdon/CaerdonWardrobe) 的**完整简体中文汉化版**：所有界面、设置、提示与弹窗文案均由我们**全量翻译**（自建完整词典），并随上游版本更新持续同步；通过 GitHub Actions 自动发布到新手盒子（插件 ID 42455「Caerdon Wardrobe 中文版」）。

## 当前版本

- **7.1.0-zhCN**（上游 v7.1.0），新手盒子适配 1.60.1（泰坦时光服）
- 完整汉化词典：`CaerdonWardrobe/localization/zhCN.lua`（`ZH` 611 条整句 + `L` 224 条提示/弹窗/短标签）
- 中文界面说明：`## Notes-zhCN`；输入 `/caerdon` 打开设置

## 目录结构

| 路径 | 说明 |
| --- | --- |
| `CaerdonWardrobe/` | 插件本体（含完整汉化词典，打包上传的内容） |
| `ncc.json` | 新手盒子创作者中心 CLI 关联配置 |
| `CHANGELOG.md` | 当前版本发版通知 |
| `.nccignore` | 打包忽略规则，确保只上传插件本体 |
| `.github/workflows/release.yml` | 打 tag 后自动发布新手盒子与 GitHub Release |

## 汉化范围与机制

汉化覆盖插件全部玩家可见文案，词典集中在 `CaerdonWardrobe/localization/zhCN.lua`：

- `ZH` 表（611 条）按整句英文索引，覆盖设置面板（图标/显示/布局/角色/物品页）、售卖/邮寄窗口、物品规则页与各类说明文字；
- `L["..."] = "..."`（224 条）覆盖提示行、弹窗、托盘菜单、窗口标题与升级对比标签；
- 界面文字统一经 `T()` / `NS.T` 查表；代码中直接以 `L[...]` 取值的键均在 `L` 表赋值；
- 参与匹配/解析的键（如 `Arrange (%d+)`、`Use: ...`、`gateway`、`Contract: ` 等）保持英文，不译；
- 非 `zhCN` 客户端原样返回英文，不受影响。

**上游更新时**：以当前汉化源码为基线合入上游新版本的代码与文件改动，保留全部已有译文，仅补译新增文案并校对用词；随后验证语法与词典覆盖、打 `CaerdonWardrobe-<上游版本>-zhCN` tag，由 GitHub Actions 发布纯插件包到新手盒子。

## 安装

将 `CaerdonWardrobe` 文件夹放入 `Interface/AddOns/`，或直接从新手盒子搜索「Caerdon Wardrobe 中文版」安装。
