# SITUATIONAL AWARENESS: The Decade Ahead — 双语存档与预测跟踪

[English](README.md) | **中文** | [在线站点](https://aznikline.github.io/situational-awareness-tracker/)

[Leopold Aschenbrenner](https://situational-awareness.ai/leopold-aschenbrenner/) 系列文章《SITUATIONAL AWARENESS: The Decade Ahead》（2024 年 6 月）的**非官方全文双语（EN ↔ 中文）存档**，外加一份**可验证的预测台账**——把文中每一条带时间戳的论断（AGI 时间线、算力建设、安全、地缘）对照公开事实逐一跟踪验证。

> **内容一览：** 9 章英文原文 + 中文全文翻译（逐段交替）、中英对照阅读器、64 条可筛选预测台账（截至 2026-07：11 兑现 / 25 部分 / 2 未兑现 / 26 待验证）、每半年一次的验证流程。

## 功能

- **9 章英文全文**（`out/` + 合并版 `situational-awareness-full.md`），解析自 [situational-awareness.ai](https://situational-awareness.ai/)
- **9 章中文全文翻译**——逐段交替（EN→ZH），数字/术语/链接原样保留（`translations/`）
- **预测台账**——49 条原始预测 → 64 条记录，按六组分类（能力时间线、算力与集群、收入与市场、安全与地缘、治理、智能爆炸），附验证状态（`prediction-ledger.md`）
- **交互式网站**（Astro + GitHub Pages）：双栏同步阅读（英/中/对照三模式）、可筛选台账 + 搜索、文章图录、检查记录——[在线站点](https://aznikline.github.io/situational-awareness-tracker/)
- **IIIa 数字深挖**——算力/电力/芯片/收入计算链拆解（`03a-deep-dive.md`，中文）
- **每半年检查流程**——可观察信号映射 + 逐期记录（`tracking/`）

## 本地构建（Quick start）

```bash
git clone https://github.com/aznikline/situational-awareness-tracker.git
cd situational-awareness-tracker
npm install

# 从源 markdown 重新生成站点数据（translations/、prediction-ledger.md、raw/）
python3 scripts/build-data.py
python3 scripts/extract-figures.py   # 下载文章图片到 public/images/

npm run dev        # 本地开发服务器
npm run build      # 静态构建 -> dist/
npm run preview    # 预览构建产物
```

部署：推送 `main` 分支 → GitHub Actions 自动重建并部署到 GitHub Pages。

## 目录结构

```
.
├── README.md / README.zh-CN.md   # 中英双语入口
├── out/                          # 英文原文（9 章 markdown）
├── situational-awareness-full.md # 英文合并全文
├── translations/                 # 中英逐段对照（9 个 *.zh.md）
├── prediction-ledger.md          # 64 条预测记录 + 截至 2026-07 状态
├── 03a-deep-dive.md              # IIIa 数字深挖（中文）
├── tracking/
│   ├── signals.md                # ⏳ 预测 → 可观察指标映射
│   └── check-status.md           # 检查记录（首条：2026-07-31）
├── raw/                          # 官网抓取的原始 HTML
├── public/images/                # 文章图片（41 张，已压缩）
├── scripts/
│   ├── build-data.py             # md → 站点数据（chapters.json、ledger.json）
│   └── extract-figures.py        # HTML → figures.json + 图片下载
├── src/                          # Astro 站点源码（页面、布局、样式）
└── html2md.py                    # HTML → markdown 解析脚本（可复现）
```

## 内容索引

| 文件 | 内容 |
|---|---|
| [prediction-ledger.md](prediction-ledger.md) | 49 条原始预测 → 64 条记录，按 A–F 分组，含验证状态 |
| [03a-deep-dive.md](03a-deep-dive.md) | IIIa 章：成本/电力/芯片/收入计算链、隐含假设、事后验证 |
| [tracking/signals.md](tracking/signals.md) | ⏳/⚠️ 预测 → 可观察先行指标 + 智能爆炸前兆预警 |
| [tracking/check-status.md](tracking/check-status.md) | 每轮检查记录 |
| [out/00-introduction.md](out/00-introduction.md) … [out/05-parting-thoughts.md](out/05-parting-thoughts.md) | 英文原文（分章） |
| [translations/*.zh.md](translations/) | 中英对照译文（逐段交替） |

## 检查流程（每半年：1 月 / 7 月）

1. 按 `tracking/signals.md` 收集可观察信号（引用来源，不凭记忆）
2. 更新 `prediction-ledger.md` 的状态列与备注
3. 在 `tracking/check-status.md` 追加一条记录（范围、结论摘要、新增事件、下次检查重点）

下次检查：**2027-01**（重点：AGI 时间线半程信号、#18 集群成本、#29 $100B 收入里程碑、#43 The Project 形态）。

## 复现与数据来源

- `html2md.py` 把 `raw/*.html`（抓自 situational-awareness.ai）解析为 `out/*.md`
- `scripts/build-data.py` 把 `translations/` 与 `prediction-ledger.md` 转换为站点 JSON 数据
- `scripts/extract-figures.py` 提取并下载 41 张文章图片到 `public/images/`（已重采样压缩；动画 GIF 转静态首帧）
- 译文由 LLM 在严格保真约束下产出：数字、单位、百分比、专有名词、链接、脚注锚点原样保留；表格数值原样、表头中文化。英文段落中的弯引号已规范化为直引号（无内容损失）

## 免责声明

文章内容版权归 Leopold Aschenbrenner，原文发布于 [situational-awareness.ai](https://situational-awareness.ai/)。本仓库为研究与个人跟踪用途的非官方存档，译文由机器辅助生成，可能存在错误。验证状态反映截至 2026-07 的公开事实，**不构成投资建议**。
