# seo-geo-social-Ai-manager

**Overseas Social Media · GEO · SEO AI Manager** — 海外社媒 GEO SEO AI 管理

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

## 📦 Prerequisites / 运行前自备三样

1. **A Google / Gmail account** — used to sign up across platforms (credentials stay in the browser/password manager, never written to files).
2. **The Ego Lite browser** — installed and reachable by the AI.
3. **Target brand / company website info** — fill `templates/brand-info-pack.md`: legal/brand name, website, public email, WhatsApp, keywords, bio, avatar. Missing fields stay blank; nothing is invented.

1. **一个 Google / Gmail 账号**：用于各平台注册；密码留在浏览器或密码管理器，不写入任何文件。
2. **Ego Lite 浏览器**：已安装且能被 AI 调用。
3. **目标客户品牌 / 公司网站信息**：填 `templates/brand-info-pack.md`（法定名/品牌名、官网、展示邮箱、WhatsApp、关键词、简介、头像）。缺项留空，不编造。

## 🚀 Quick start / 快速开始

1. Fill the brand pack: `templates/brand-info-pack.md`.
2. Confirm browser readiness and assess eligibility per platform; high-risk platforms are manual-only.
3. Complete Tier 1 (Facebook, Instagram, YouTube, LinkedIn), then Tier 2 → 3 → 4.
4. Collect verified profile URLs, fill the tracker, produce the `sameAs` patch proposal and follow-up checklist.

1. 填写品牌信息包 `templates/brand-info-pack.md`。
2. 确认浏览器就绪，逐平台评估资格；高风险平台仅人工操作。
3. 先做第一梯队（FB / IG / YouTube / LinkedIn），再按二 → 三 → 四梯队推进。
4. 收集已验证主页链接，填追踪表，产出 `sameAs` 补丁建议与待办清单。

## 📁 Structure / 目录结构

```
seo-geo-social-Ai-manager/
├── SKILL.md                        # Agent behavior rules (English)
├── README.md                       # This file (EN + 中文)
├── LICENSE                         # Usage terms: no commercial resale / redistribution
├── examples/
│   └── example-brake-pad-brand.md  # One worked end-to-end example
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
