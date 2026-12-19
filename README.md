# seo-geo-social-Ai-manager

**Overseas Social Media · GEO · SEO AI Manager** — 海外社媒 GEO SEO AI 管理

![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)
![Release](https://img.shields.io/github/v/release/factoryforxps/seo-geo-social-Ai-manager)
![Stars](https://img.shields.io/github/stars/factoryforxps/seo-geo-social-Ai-manager)
![Agent Skill](https://img.shields.io/badge/Agent%20Skills-SKILL.md-2ea44f)
![skills.sh](https://img.shields.io/badge/skills.sh-listed-3b82f6)

![seo-geo-social-Ai-manager — overseas social matrix, NAP consistency, sameAs entity footprint](assets/cover.jpg)

> Drives the **Ego Lite browser** to discover, assess, create/complete, verify, and maintain overseas social media and backlink profiles for off-page SEO, GEO entity consistency (NAP + `sameAs`), and a cross-linked social matrix.
>
> 驱动 **Ego Lite 浏览器**，对海外社媒与外链平台做发现、评估、创建/完善、验证与维护：站外 SEO 外链、GEO 实体一致性（NAP + `sameAs`）、社媒矩阵互链。
>
> **Free download · free for your own business · CC BY-NC 4.0**（免费下载、免费自用；非商业转发请署名，商用转售需授权）· 自带确定性脚本（v1.2）· 自动生成离线 HTML 工作台 · 人在环，不自动注册、不绕过验证码。

### 👀 先看效果 / See it in 5 seconds

![offline HTML workbench — 40 platforms, KPIs, progress bar, platform table](assets/dashboard.png)

一个跑完的示例：`40` 个平台清单、主资料 NAP、已验证 / 进行中 / 需人工 / sameAs 候选 6 个 KPI、按状态筛选的 40 行进度表，全部在**一个离线 HTML 文件**里，双击打开。

### 🎯 给谁用 / Who it's for

**做外贸 / B2B 出海的运营和老板**：要铺海外社媒和外链、想让 AI 搜索（ChatGPT / 豆包 / Perplexity）认得自己品牌，又不想把公司名、地址、电话在 40 个平台一个个手动填表的人。

For export / B2B marketers who are tired of typing the same company name, address and phone into 40 platform forms — and want their `sameAs` entity footprint to stay consistent everywhere.

### ⚡ 30 秒装上 / Install in 30 seconds

| 方式 | 怎么做 |
|---|---|
| **skills.sh（推荐）** | `npx skills add factoryforxps/seo-geo-social-Ai-manager` |
| **GitHub 下载** | 右上角 **Code → Download ZIP** → 解压出 `SKILL.md`（zip 顶层就是它）→ 拖进 WorkBuddy / 豆包「上传技能」 |
| **Release 附件** | [v1.2.0 zip](https://github.com/factoryforxps/seo-geo-social-Ai-manager/releases/latest/download/seo-geo-social-Ai-manager-v1.2.0.zip)（同结构，`python scripts/selftest.py` 13 项自测可先跑） |

装好后直接派活（复制即用）：

> 用社媒矩阵 Skill 先按清单检查 40 个平台的资料完整度，列出哪些能自动处理、哪些需要我人工操作，并生成工作台给我看；先不要批量注册或发布任何内容。

### 🚫 它不做什么 / What it refuses to do

- **不自动注册账号、不绕过验证码**：注册确认与验证码永远由你本人完成
- **不批量群发、不刷互动**
- **不承诺**排名 / 收录 / 被 AI 推荐 / 涨粉（平台清单与默认策略核对日期 2026-12-18，执行前以平台最新条款为准）

### 🧩 它怎么运转 / How the pieces fit

`SKILL.md`（AI 做判断与写作）→ **Ego Lite 浏览器**（开网页、填资料）→ `scripts/*.py`（记账、校验、合并 sameAs）→ `dashboard.html`（离线工作台，双击打开、无需联网）

---

## ✨ What it does / 做什么

- Builds a **40-platform** overseas profile footprint by value tier (`references/platforms.md`; list & default policies reviewed 2026-12-18 — always re-check live terms).
- Keeps NAP (name / address / phone / website) identical against one master profile (`brand.json`).
- Captures **verified** public profile URLs and produces a `sameAs` JSON-LD **patch proposal** (published only after site-owner confirmation).
- Produces a status tracker, a markdown progress report, a follow-up checklist, and a **self-contained offline HTML workbench (`dashboard.html`)** you can open in any browser.

- 按价值梯队在 **40 个**海外社媒与外链平台搭建 profile 矩阵（清单与默认策略核对日期 2026-12-18，执行前以平台最新条款为准）。
- 以单一主数据 `brand.json` 为准统一 NAP；只收录**已验证**的公开主页 URL，生成官网 `sameAs` 补丁建议（经网站负责人确认后才发布）。
- 产出状态追踪表、进度报告、后续待办清单，以及一个**自动生成的离线 HTML 工作台**（双击打开即可看 40 个平台进度）。

## 🧰 Built-in toolkit / 自带工具脚本（v1.1 新增）

Python 3.10+，**零第三方依赖**。脚本负责"记账、校验、合并"，AI 负责判断、写作与转人工；**不做自动注册、自动登录、不绕过验证码**。

| Script | Purpose | Notes |
|---|---|---|
| `scripts/init_brand.py` | 建品牌项目：`brand.json` + 40 行 `tracker.csv` + `history.log` | 缺失字段保持 `null`，绝不编造 |
| `scripts/update_status.py` | 按状态机流转、写入追踪表与历史 | 强校验：真实 URL / 验证方式 / 审批 / 拒绝疑似密码 OTP 文本 |
| `scripts/check_profiles.py` | 批量检查主页可达性、登录墙、官网链接的 `rel` 属性 | 默认只读；`--write` 仅更新 `last_checked` 与备注；不会自动升级状态 |
| `scripts/merge_sameas.py` | 读取现有 JSON-LD，**只增量合并**已验证 URL，输出 `sameas-patch.json` | 不修改官网；保留原有字段；仅建议 |
| `scripts/build_report.py` | 生成 `report.md`（漏斗、分梯队进度、待办、风险） | 质量 > 数量 |
| `scripts/build_dashboard.py` | **生成离线 HTML 工作台 `dashboard.html`**：KPI 卡片、总进度 + 梯队进度条、可搜索/筛选的 40 平台表、下一步待办、`sameAs` JSON 预览 | 纯本地单文件、无 CDN、无外链、数据内嵌；`--open` 直接打开 |
| `scripts/selftest.py` | 13 项离线自测（含本地 HTTP 服务与工作台渲染） | `python scripts/selftest.py` |

```bash
python scripts/selftest.py                 # 13 offline tests, no network needed
python scripts/init_brand.py projects/acme --name "ACME Brake" --website https://www.example.com \
  --email sales@example.com --whatsapp +8613800000000 --keywords "brake pads, truck brake parts"
```

## 📊 自动生成 HTML 工作台 / Offline HTML workbench

跑完一轮（或每次更新 `tracker.csv` 之后）执行：

```bash
python scripts/build_dashboard.py projects/acme            # 生成 projects/acme/dashboard.html
python scripts/build_dashboard.py projects/acme --open     # 生成并直接用浏览器打开
```

- **单个 HTML 文件**：数据以内嵌 JSON 写入页面，双击即可在任意浏览器打开；不联网、无 CDN、无第三方字体、无外部脚本。
- **页面内容**：品牌 NAP 主资料卡；6 个 KPI（平台总数 / 已验证 / 进行中 / 需人工 / 受阻 / sameAs 候选）；总进度条；`待处理 / 进行中 / 已完成 / 受阻` 筛选 + 关键词搜索的 40 平台表（平台、梯队、状态、策略、公开主页 URL、验证方式、下次动作）；下一步待办；梯队进度条；已验证 URL 的 `sameAs` JSON 预览 + 一键复制。
- **安全**：所有数据按不可信文本渲染（`textContent`），`</script>` 等会转义；页面含品牌与项目数据，属**私密工作文件**——不要部署到公网、不要提交进公开仓库，也不要写入任何密码 / 验证码 / Cookie。

## 🔄 Workflow / 工作流

```mermaid
flowchart LR
  A[Brand info pack<br/>品牌信息包] --> B[Discover & assess<br/>发现 / 评估平台]
  B --> C{Auto-register allowed?<br/>允许自动注册?}
  C -- manual_only --> H[Human takeover<br/>人工注册/验证]
  C -- limited --> D[Human confirms sign-up<br/>在环确认后执行]
  H --> E[Verify public profile<br/>验证主页]
  D --> E
  E --> F[Tracker + sameAs patch<br/>追踪表 + 补丁建议]
  F --> G[Report + follow-up checklist<br/>报告 + 待办清单]
```

## 📦 Prerequisites / 运行前自备三样

1. **A Google / Gmail account** — used by the human to sign up across platforms (credentials stay in the browser/password manager, never written to files).
2. **The Ego Lite browser** — installed and reachable by the AI.
3. **Target brand / company website info** — fill `templates/brand-info-pack.md` or pass flags to `scripts/init_brand.py`. Missing fields stay blank; nothing is invented.

1. **一个 Google / Gmail 账号**：由本人用于各平台注册；密码留在浏览器或密码管理器，不写入任何文件。
2. **Ego Lite 浏览器**：已安装且能被 AI 调用。
3. **目标客户品牌 / 公司网站信息**：填 `templates/brand-info-pack.md` 或传给 `scripts/init_brand.py`；缺项留空，不编造。

## 🚀 Quick start / 快速开始

### A. Skills CLI（一行安装，适用于 Claude Code / Codex / Cursor / WorkBuddy 等 Agent Skills 客户端）

```bash
npx skills add factoryforxps/seo-geo-social-Ai-manager
```

> 如果市场尚未索引到该技能，请用下面的 B 方式（克隆或 Release zip），再按同样方式放入 skills 目录。

### B. Clone / Release zip（任何环境可用）

```bash
git clone https://github.com/factoryforxps/seo-geo-social-Ai-manager.git
# 或到 Releases 下载 seo-geo-social-Ai-manager-v1.2.0.zip
```

**Install as a Skill / 作为 Skill 安装**

1. Clone, download the Release zip, or use the Skills CLI.
2. Put the whole `seo-geo-social-Ai-manager/` folder into your Agent's skills directory so `SKILL.md` sits at its root (for WorkBuddy you can also upload the zip via「技能 → 添加技能 → 上传技能」).
3. Let the Agent read `SKILL.md`, then create a brand project with `scripts/init_brand.py`.

1. 克隆仓库、下载 Release zip，或用上面的 Skills CLI。
2. 把整个 `seo-geo-social-Ai-manager/` 目录放进 Agent 的 skills 目录（`SKILL.md` 在根目录）；WorkBuddy 也可在「技能 → 添加技能 → 上传技能」直接上传 zip。
3. 让 Agent 读 `SKILL.md`，再用 `scripts/init_brand.py` 建品牌项目。

**Run order / 执行顺序**

1. `init_brand.py` 建项目（缺什么留空进待办）。
2. 确认 Ego Lite 浏览器就绪；逐平台评估资格，`manual_only` 只出人工清单。
3. 先做实第一梯队（FB / IG / YouTube / LinkedIn），再按二 → 三 → 四梯队推进；注册、验证码、2FA 由本人确认，AI 只做准备与记录。
4. 主页公开后跑 `check_profiles.py --write`；确认归属后 `update_status.py --status VERIFIED ...`。
5. `merge_sameas.py` 产出 `sameas-patch.json`（经网站负责人确认后发布）；`build_report.py` 出报告；`build_dashboard.py` 生成 `dashboard.html` 工作台并打开给客户看进度。

## 📊 Demo output / 演示成品

Ready-to-view output for a fictional brake-pad brand — tracker rows, a finished `sameAs` JSON-LD patch, and a follow-up checklist: [`examples/demo-output.md`](examples/demo-output.md).

虚构刹车片品牌的可直接查看产出：追踪表、成品 `sameAs` 补丁、待办清单 —— [`examples/demo-output.md`](examples/demo-output.md)。

## 🌐 Availability / 获取方式

- **Free download**：GitHub 仓库 + Release `v1.2.0`（附 zip）+ Skills CLI 一行安装。全部免费，无付费版、无引流话术。
- **国内访问**：如直连 GitHub 不稳定，可在 Release 下载 zip；国内镜像同步后在此补充链接。
- **License**：CC BY-NC 4.0——个人与企业自身业务使用免费；非商业转发请署名并保留许可；商用转售 / 二次打包售卖需书面授权。

## ❓ FAQ / 常见问题

运行问题、合规边界、凭据管理、`sameAs` 回填条件、脚本用法、商用授权等，见 [`FAQ.md`](FAQ.md)。

## 📁 Structure / 目录结构

```
seo-geo-social-Ai-manager/
├── SKILL.md                        # Agent behavior rules (English)
├── README.md                       # This file (EN + 中文)
├── FAQ.md                          # Frequently asked questions (EN + 中文)
├── LICENSE                         # CC BY-NC 4.0
├── llms.txt                        # Machine-readable summary for AI search engines
├── assets/
│   └── cover.jpg                   # Repo social preview / README cover
├── examples/
│   ├── example-brake-pad-brand.md  # One worked end-to-end example
│   └── demo-output.md              # Ready-to-view tracker / sameAs patch / checklist
├── references/
│   └── platforms.md                # 40-platform checklist by tier (checked 2026-12-18)
├── scripts/                        # Deterministic toolkit (Python stdlib only)
│   ├── common.py
│   ├── init_brand.py
│   ├── update_status.py
│   ├── check_profiles.py
│   ├── merge_sameas.py
│   ├── build_report.py
│   ├── build_dashboard.py         # offline HTML workbench generator
│   ├── selftest.py
│   └── tests/test_scripts.py      # 13 offline tests
└── templates/
    ├── brand-info-pack.md          # Brand NAP, keywords, assets, account checklist
    ├── sameas-jsonld.md            # Organization JSON-LD with sameAs array
    └── profile-tracker.csv         # 40-row tracker skeleton
```

## 🛡 Compliance / 合规提醒

- Follow each platform's terms; no bulk spam sign-ups, no fake engagement.
- **No automated account creation, no automated login, no credential handling by the Agent**; sign-up, CAPTCHA, 2FA and publishing are done by the authorized human, who never pastes passwords/OTPs/recovery codes into chat. 不自动注册、不自动登录、不代管密码，也不索要或保存任何密码 / 验证码 / 恢复码；遇到验证码 / 2FA 立即转人工。
- Q&A/community: value first, link only when relevant.
- Do not bypass CAPTCHA or verification; mark blocked/skipped with a reason.
- No passwords, recovery codes, OTP, cookies, or private data in any shared file.
- Human review before publishing any profile, content or `sameAs` patch.
- 遵守平台条款，不批量垃圾注册、不刷量；社区先价值输出再留链；不绕过验证码/验证；密码/OTP/Cookie/机密不进共享文件；上线前人工复核。

## 📄 License

Content, templates and scripts are licensed under **CC BY-NC 4.0** (Attribution-NonCommercial 4.0 International). Free for personal and business self-use; non-commercial sharing is allowed with attribution; commercial resale or repackaging for sale requires written permission. See `LICENSE`.

本 Skill 的内容、模板与脚本采用 **CC BY-NC 4.0**：个人与企业自身业务使用免费；非商业转发请署名并保留本许可；商用转售或二次打包售卖需事先书面授权。详见 `LICENSE`。

---

If this project is useful, please ⭐ star the repo to bookmark it and follow updates. Star 是最低成本的收藏，也能帮更多外贸人看到它。
如果对你有帮助，欢迎点 ⭐ Star 收藏并关注更新。
