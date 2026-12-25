# Caerdon Wardrobe 中文版

魔兽世界「泰坦时光服」与正式服通用的物品标记插件汉化版：在背包、银行、拍卖行、商人、公会银行、拾取窗口等界面上标记未学外观、配方、宠物、坐骑、玩具、装备升级、任务物品，以及可放心出售或邮寄给小号的物品。

本仓库同步上游 [Caerdon/CaerdonWardrobe](https://github.com/Caerdon/CaerdonWardrobe) 并做简体中文增量汉化，通过 GitHub Actions 自动发布到新手盒子（插件 ID 42455「Caerdon Wardrobe 中文版」）。

## 当前版本

- **7.1.0-zhCN**（上游 v7.1.0），适配 1.60.1（泰坦时光服）及正式服
- 汉化词典：`CaerdonWardrobe/localization/zhCN.lua`（`ZH` 609 条 + `L` 221 条）
- 中文界面说明：`## Notes-zhCN`；输入 `/caerdon` 打开设置

## 目录结构

| 路径 | 说明 |
| --- | --- |
| `CaerdonWardrobe/` | 插件本体（运行期文件，打包上传的内容） |
| `zhCN-dev/` | 汉化词典源码、增量构建与遗漏检查脚本 |
| `ncc.json` | 新手盒子创作者中心 CLI 关联配置 |
| `CHANGELOG.md` | 当前版本发版通知 |
| `.github/workflows/release.yml` | 打 tag 后自动发布新手盒子与 GitHub Release |

## 汉化机制

上游 2.x/7.x 的界面文案经 `NS.T` 查表，词典集中在 `CaerdonWardrobe/localization/zhCN.lua`：

- `ZH` 表按整句英文索引，覆盖设置面板、售卖/邮寄窗口、物品规则与提示文案；
- `L["..."] = "..."` 覆盖提示行、弹窗、窗口标题与升级对比标签；
- 参与匹配/解析的键（如 `Arrange (%d+)`、`Use: ...`、`gateway` 等）保持英文；
- 非 `zhCN` 客户端原样返回英文，不受影响。

上游更新时按 `zhCN-dev/README.md` 的增量流程三方合并、补译新键、运行 `build_zh.py` 与 `check_zh.py`，再打 `CaerdonWardrobe-<版本>-zhCN` tag 触发发版。

## 安装

将 `CaerdonWardrobe` 文件夹放入 `Interface/AddOns/`，或直接从新手盒子搜索「Caerdon Wardrobe 中文版」安装。
