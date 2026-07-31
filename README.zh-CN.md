# SITUATIONAL AWARENESS: The Decade Ahead — 存档与预言跟踪

[English](README.md) | **中文**

[Leopold Aschenbrenner](https://situational-awareness.ai/leopold-aschenbrenner/) 系列文章《SITUATIONAL AWARENESS: The Decade Ahead》（2024 年 6 月，[situational-awareness.ai](https://situational-awareness.ai/)）的非官方存档与长期预言验证项目。

## 这是什么

- **9 章英文全文**：从官网抓取解析（`out/`，另有合并版 `situational-awareness-full.md`）
- **9 章中英对照译文**：逐段交替格式（英文段落后紧跟中文翻译），数字/术语/链接原样保留（`translations/`）
- **预言台账**：从全系列提取 49 条带时间戳预测，对照截至 2026-07 的公开事实验证：11 ✅ / 25 ⚠️ / 2 ❌ / 26 ⏳（`prediction-ledger.md`）
- **IIIa 数字深挖**：算力/电力/芯片/收入四条计算链拆解（`03a-deep-dive.md`）
- **长期检查流程**：每半年一次的验证循环（`tracking/`）

## 目录结构

```
.
├── README.md / README.zh-CN.md   # 中英文双入口（可切换）
├── out/                          # 英文原文（9 章 markdown）
├── situational-awareness-full.md # 英文合并全文
├── translations/                 # 中英逐段对照（9 个 *.zh.md）
├── prediction-ledger.md          # 64 条预言记录 + 截至 2026-07 状态
├── 03a-deep-dive.md              # IIIa 数字深挖（中文）
├── tracking/
│   ├── signals.md                # ⏳ 预测 → 可观察指标映射
│   └── check-status.md           # 检查记录（首条：2026-07-31）
├── raw/                          # 官网抓取的原始 HTML
└── html2md.py                    # HTML → markdown 解析脚本（可复现）
```

## 内容索引

| 文件 | 内容 |
|---|---|
| [prediction-ledger.md](prediction-ledger.md) | 49 条原始预测 → 64 条记录，按 A–F 六组分类，含验证状态 |
| [03a-deep-dive.md](03a-deep-dive.md) | IIIa 章：成本/电力/芯片/收入计算链、隐含假设、事后验证 |
| [tracking/signals.md](tracking/signals.md) | ⏳/⚠️ 预测映射到可观察先行指标 + 智能爆炸前兆预警清单 |
| [tracking/check-status.md](tracking/check-status.md) | 每轮检查记录 |
| [out/00-introduction.md](out/00-introduction.md) … [out/05-parting-thoughts.md](out/05-parting-thoughts.md) | 英文原文（分章） |
| [translations/*.zh.md](translations/) | 中英对照译文（逐段交替） |

## 检查流程（每半年：1 月 / 7 月）

1. 按 `tracking/signals.md` 收集可观察信号（引用来源，不凭记忆）
2. 更新 `prediction-ledger.md` 的状态列与备注
3. 在 `tracking/check-status.md` 追加一条记录（范围、结论摘要、新增事件、下次检查重点）

下次检查：**2027-01**（重点：AGI 时间线半程信号、#18 集群成本、#29 $100B 收入里程碑、#43 The Project 形态）。

## 复现

`html2md.py` 把 `raw/*.html` 解析为 `out/*.md`：

```
python3 html2md.py raw/ out/
```

译文由 LLM 在严格保真约束下产出（数字、单位、百分比、专有名词、链接、脚注锚点原样保留；表格数值原样、表头中文化）。注：英文段落中的弯引号已规范化为直引号（无内容损失）。

## 免责声明

文章内容版权归 Leopold Aschenbrenner，原文发布于 [situational-awareness.ai](https://situational-awareness.ai/)。本仓库为研究与个人跟踪用途的非官方存档，译文由机器辅助生成，可能存在错误。验证状态反映截至 2026-07 的公开事实，不构成投资建议。
