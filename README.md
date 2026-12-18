# seo-geo-social-Ai-manager

**Overseas Social Media · GEO · SEO AI Manager** — 海外社媒 GEO SEO AI 管理

![License](https://img.shields.io/badge/License-NC--ND--no-redistribution-blue)
![Release](https://img.shields.io/github/v/release/factoryforxps/seo-geo-social-Ai-manager)
![Top language](https://img.shields.io/github/languages/top/factoryforxps/seo-geo-social-Ai-manager)
![Stars](https://img.shields.io/github/stars/factoryforxps/seo-geo-social-Ai-manager)

![seo-geo-social-Ai-manager — overseas social matrix, NAP consistency, sameAs entity footprint](https://aka.doubaocdn.com/s/olYp2aC3WF)

> Drives the **Ego Lite browser** to discover, assess, create/complete, verify, and maintain overseas social media and backlink profiles for off-page SEO, GEO entity consistency (NAP + `sameAs`), and a cross-linked social matrix.
>
> 驱动 **Ego Lite 浏览器**，对海外社媒与外链平台做发现、评估、创建/完善、验证与维护：站外 SEO 外链、GEO 实体一致性（NAP + `sameAs`）、社媒矩阵互链。
>
> Source-available · non-commercial · no redistribution. 源码可见、非商业、禁止再分发；**不是** OSI 开源协议。

---

## ✨ What it does / 做什么

- Builds a 40-platform overseas profile footprint by value tier (`references/platforms.md`).
- Keeps NAP (name / address / phone / website) identical against one master profile.
- Captures **verified** public profile URLs and produces a `sameAs` JSON-LD **patch proposal** (published only after site-owner confirmation).
- Produces a status tracker and a follow-up checklist reminding the customer to finish the remaining GEO/SEO registration and content.

- 按价值梯队在 40 个平台搭建海外 profile 矩阵；以单一主数据为准统一 NAP；收集已验证主页 URL，生成官网 `sameAs` 补丁建议；产出状态追踪表与后续待办清单，提醒客户补齐剩余 GEO/SEO。

## 🔄 Workflow / 工作流

```mermaid
flowchart LR
  A[Brand info pack<br/>品牌信息包] --> B[Discover & assess<br/>发现 / 评估平台]
  B --> C[Complete Tier 1 to 4<br/>完善账号资料]
  C --> D{Captcha / 2FA<br/>验证拦截?}
  D -- Yes --> H[Human takeover<br/>人工接管]
  D -- No --> E[Verify public profile<br/>验证主页]
  E --> F[Tracker + sameAs patch<br/>追踪表 + 补丁建议]
  F --> G[Follow-up checklist<br/>待办清单]
```

## 📦 Prerequisites / 运行前自备三样

1. **A Google / Gmail account** — used to sign up across platforms (credentials stay in the browser/password manager, never written to files).
2. **The Ego Lite browser** — installed and reachable by the AI.
3. **Target brand / company website info** — fill `templates/brand-info-pack.md`: legal/brand name, website, public email, WhatsApp, keywords, bio, avatar. Missing fields stay blank; nothing is invented.

1. **一个 Google / Gmail 账号**：用于各平台注册；密码留在浏览器或密码管理器，不写入任何文件。
2. **Ego Lite 浏览器**：已安装且能被 AI 调用。
3. **目标客户品牌 / 公司网站信息**：填 `templates/brand-info-pack.md`（法定名/品牌名、官网、展示邮箱、WhatsApp、关键词、简介、头像）。缺项留空，不编造。

## 🚀 Quick start / 快速开始

### A. Skills CLI（市场收录后一键安装）

```bash
npx skills add factoryforxps/seo-geo-social-Ai-manager
```

> 若命令提示未找到该技能，说明尚未被市场索引；请改用下面的 B 方式手动安装。

### B. Clone / download（兜底，任何环境可用）

```bash
git clone https://github.com/factoryforxps/seo-geo-social-Ai-manager.git
```

**Install as a Skill / 作为 Skill 安装**

1. Clone or download this repository.
2. Copy the whole `seo-geo-social-Ai-manager/` folder into your Agent's skills directory, so that `SKILL.md` sits at the root of the folder.
3. Fill `templates/brand-info-pack.md`, then let the Agent run the workflow in `SKILL.md`.

1. 克隆或下载本仓库。
2. 把整个 `seo-geo-social-Ai-manager/` 目录复制到 Agent 的 skills 目录，确保 `SKILL.md` 在该目录根下。
3. 填写 `templates/brand-info-pack.md`，再按 `SKILL.md` 的流程执行。

**Run order / 执行顺序**

1. Fill the brand pack: `templates/brand-info-pack.md`.
2. Confirm browser readiness and assess eligibility per platform; high-risk platforms are manual-only.
3. Complete Tier 1 (Facebook, Instagram, YouTube, LinkedIn), then Tier 2 → 3 → 4.
4. Collect verified profile URLs, fill the tracker, produce the `sameAs` patch proposal and follow-up checklist.

1. 填写品牌信息包 `templates/brand-info-pack.md`。
2. 确认浏览器就绪，逐平台评估资格；高风险平台仅人工操作。
3. 先做第一梯队（FB / IG / YouTube / LinkedIn），再按二 → 三 → 四梯队推进。
4. 收集已验证主页链接，填追踪表，产出 `sameAs` 补丁建议与待办清单。

## 📊 Demo output / 演示成品

See a ready-to-view result for a fictional brake-pad brand: tracker rows, a finished `sameAs` JSON-LD patch, and a follow-up checklist — [`examples/demo-output.md`](examples/demo-output.md).

查看虚构刹车片品牌的可直接查看产出：追踪表、成品 `sameAs` 补丁、待办清单 —— [`examples/demo-output.md`](examples/demo-output.md)。

## 🌐 Availability / 收录与获取

- **当前分发**：GitHub 源码 + Release `v1.0.0`。未上架 skills.sh、其他海外 Agent 市场，也未上架国内智能体平台（扣子 / TRAE / 元器 / 文心 / 百炼等）。
- **国内镜像**：Gitee / GitCode 镜像待同步，链接建立后回填于此；国内网络直连 GitHub 不稳定时，优先走镜像。
- **安装口径**：A 方式依赖市场索引；未收录前以 B 方式（克隆 / 下载目录）为准。

## ❓ FAQ / 常见问题

运行问题、合规边界、凭据管理、sameAs 回填条件、商用授权等，见 [`FAQ.md`](FAQ.md)。

## 📁 Structure / 目录结构

```
seo-geo-social-Ai-manager/
├── SKILL.md                        # Agent behavior rules (English)
├── README.md                       # This file (EN + 中文)
├── FAQ.md                           # Frequently asked questions (EN + 中文)
├── LICENSE                         # Usage terms: no commercial resale / redistribution
├── assets/                          # Cover / demo visuals (待入库)
├── examples/
│   ├── example-brake-pad-brand.md  # One worked end-to-end example
│   └── demo-output.md               # Ready-to-view tracker / sameAs patch / checklist
├── references/
│   └── platforms.md                # 40-platform checklist by tier
└── templates/
    ├── brand-info-pack.md          # Brand NAP, keywords, assets, account checklist
    ├── sameas-jsonld.md            # Organization JSON-LD with sameAs array
    └── profile-tracker.csv         # Result tracker skeleton
```

## 🛡 Compliance / 合规提醒

- Follow each platform's terms; no bulk spam sign-ups, no fake engagement.
- Q&A/community: value first, link only when relevant.
- Do not bypass CAPTCHA or verification; mark blocked/skipped with a reason.
- No passwords, recovery codes, OTP, cookies, or private data in any shared file.
- Human review before publishing any profile or content.
- 遵守平台条款，不批量垃圾注册、不刷量；社区先价值输出再留链；不绕过验证码/验证；密码/OTP/Cookie/机密不进共享文件；上线前人工复核。

## 📄 License

Free for your own business use. Commercial resale, repackaging, redistribution, and removal of the copyright notice are prohibited without written authorization. See `LICENSE`.

本 Skill 免费供自身业务使用；未经书面授权，禁止商用转售、二次打包、再分发，禁止删除版权声明。详见 `LICENSE`。

---

If this project is useful, please ⭐ star the repo to follow updates.
如果对你有帮助，欢迎点 ⭐ Star 关注更新。
