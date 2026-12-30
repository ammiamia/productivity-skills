# Productivity Skills

从实际内容制作、SEO、设计与客服工作中提炼的可复用 AI 工作流。可供支持 SKILL.md 的智能体加载，也可将文件直接交给其他 AI 阅读。

## 使用

复制需要的完整 skill 目录；先配置自己的产品事实、目标渠道、素材和工具。工具不可用时如实说明，不模拟调用结果。定时任务仅在明确请求时创建；文案制作不自动授权发送、发布或退款。示例账号、时间和风格不是新任务的默认授权。

## 技能目录

| Skill | 用途 |
|---|---|
| [interview-notes](skills/interview-notes/SKILL.md) | 根据招聘面试实录整理中文面试纪要、三点结论及分项目问答。 |
| [saas-product-motion](skills/saas-product-motion/SKILL.md) | Plan and create SaaS UI feature animations with purposeful camera movement, transitions and readable emphasis for website heroes. |
| [denote-daily-support-triage](skills/denote-daily-support-triage/SKILL.md) | Daily customer-complaint triage for a SaaS product — read the support mailbox, the user-chat inbox and an order-feedback sheet every weekday morning, reply to customers in a natural, human tone, log anything needing manual handling (cancellations, refunds, billing checks) into a triage table, and on Fridays add a weekly feedback summary aimed at reducing cancellations and refunds. |
| [evidence-led-social-marketing](skills/evidence-led-social-marketing/SKILL.md) | Research advertising creative signals and draft varied social posts with traceable claims and product relevance. |
| [native-subtitle-quote-image](skills/native-subtitle-quote-image/SKILL.md) | Create video quote collages from real frames, preserving burned-in subtitles or explicitly labeling reviewed drawn subtitles. |
| [page-seo-checker](skills/page-seo-checker/SKILL.md) | Audit existing SEO content or rendered pages for metadata, content, links, localization and factual consistency. |
| [page-seo-generator](skills/page-seo-generator/SKILL.md) | Research and write product landing pages or free-tool pages from verified product facts and an approved page structure. |
| [page-seo-generator-i18n](skills/page-seo-generator-i18n/SKILL.md) | Localize approved SEO pages while preserving facts, metadata decisions and correct language routes. |
| [purple-saas-visuals](skills/purple-saas-visuals/SKILL.md) | Create minimal lavender SaaS illustrations with soft white UI cards and restrained depth. |
| [seo-image-generator](skills/seo-image-generator/SKILL.md) | Plan and create product-page illustrations, choosing editable UI graphics or generated imagery according to the claim. |
| [viral-product-shorts](skills/viral-product-shorts/SKILL.md) | 最新爆款选品视频，核验商品趋势、锁定原选品、按参考节奏剪辑及验收。 |
| [long-form-video-editing](skills/long-form-video-editing/SKILL.md) | 长视频教程剪辑，覆盖参考片分析、章节衔接、连续运镜、旁白与成片检查。 |
| [shorts-production](skills/shorts-production/SKILL.md) | Produce evidence-backed ecommerce Shorts with verified picks, synchronized presenter audio, subtitles and a publish pack. |
| [social-ad-breakdown](skills/social-ad-breakdown/SKILL.md) | 筛选近期社媒广告，核验数据并制作带 AI 复刻对照的中文拆解短片、封面和发布稿。 |
| [shopify-store-thread](skills/shopify-store-thread/SKILL.md) | 独立筛选 Shopify 店铺，用户验证插件截图后，输出两条英文 X 案例串推。 |
| [social-content-replica](skills/social-content-replica/SKILL.md) | Social marketing replication — save imitable social content as inspirations, replicate it in a benchmark account's tone for your product, keep drafts short and readable, and syndicate one draft across X, Threads, Facebook and Xiaohongshu without touching the original. |
| [interview-questions](skills/interview-questions/SKILL.md) | 从候选人简历按公司逐项准备面试问题，结合笔试追问实际贡献、数据归因与岗位应用。 |
| [threads-daily-prompt](skills/threads-daily-prompt/SKILL.md) | Daily topic picks for a Threads column that shares AI image prompts — find 3 trending, reproducible photo-restyle plays from real social posts each morning, save them as inspirations only (never write the post), and report one line per pick. |

## 选择与边界

- 做社媒广告拆解、原片与复刻的对比视频或延续爆款灵感系列 → social-ad-breakdown。
- 已给参考帖子 → social-content-replica；需要从近期广告信号找新角度 → evidence-led-social-marketing。
- 最新爆款选品视频、原选品换剪法 → viral-product-shorts，独立使用。长视频教程和多章节讲解 → long-form-video-editing；其他电商短视频 → shorts-production；做真实视频字幕截图拼图 → native-subtitle-quote-image。
- 写页面、检查页面、本地化和配图分别使用对应 SEO skill；无需一次加载全部。
- purple-saas-visuals 是指定风格，不覆盖其他品牌视觉。

## 本次整理依据

见 [审阅记录](AUDIT.md)。本仓库不包含私人聊天、客户记录、凭据、人物参考照片或原始项目部署身份。

## 持续维护

相关任务开始同步，完成后仅沉淀已验证的经验。常规改进自动提交，重大变化走 draft PR。详细边界、新机器接入和失败恢复见 [维护流程](MAINTENANCE.md)。

```bash
python scripts/skills_repo.py sync
python scripts/skills_repo.py check
```

视频字幕和短视频技能已附可运行脚本；具体依赖、输入格式和限制见各技能的 references。CI 自动检查结构，不代替实际视听和语义检查。
