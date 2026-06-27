# 确定性边界（M1）— 版本锚点与外部引用清单

本文件登记本书引用的所有外部资料的精确版本锚点，用途：

- **校对时**：核对书中引文、转述、数据点与原始资料一致
- **更新时**：上游工具发版或新论文出现时，对照本文件判断哪些章节需要刷新
- **追溯**：多年后仍能定位"当时本书引用的具体是哪个版本"

## 引用范围说明

本书是方法卷，不深读单一项目代码仓库，因此没有"上游 commit hash"概念。所有引用按以下五类整理，每条记录：

- 编号（按方法论聚类）
- 作者 / 出处
- 标题
- 发布日期（已知精确到日，否则到月或年）
- 原文 URL
- archive.org snapshot URL（已抓取的标 URL，未抓取的标 ❗）
- 在本书哪些章节被引用

完整资料卡（含中心论点 / 关键引文 / 作者态度等深度整理）保存在独立资料库，本书通过编号引用。

## 起草时间戳

**本书起草时间**：2026-06-25

工具生态时效性强，所有工具相关判断（尤其 SDD 章）打此时间戳。

## 一、方法论源流（奠基性文本）

| 编号 | 作者 | 标题 | 日期 | URL | 章节 |
|------|------|------|------|-----|------|
| D-03 | Martin Fowler | Ubiquitous Language（bliki 词条） | 长期 | https://martinfowler.com/bliki/UbiquitousLanguage.html | 第 3 章 DDD |
| D-11 | Martin Fowler | Bounded Context（bliki 词条） | 长期 | https://martinfowler.com/bliki/BoundedContext.html | 第 2 章（"语义边界"命名沿用社区对限界上下文的描述，Fowler 定性"语言改变处即边界"为根据） |
| D-T-10 | David Heinemeier Hansson | TDD is dead. Long live testing. | 2014-04 | https://dhh.dk/2014/tdd-is-dead-long-live-testing.html | 第 5、9 章 |
| D-T-11 | Stack Overflow | Stack Overflow Developer Survey 2025 | 2025 | https://survey.stackoverflow.co/2025/ | 第 1 章 |
| M-01 | Frederick P. Brooks | No Silver Bullet: Essence and Accidents of Software Engineering | 1986 | （论文，收入《人月神话》纪念版） | 第 1 章、《方法的适用范围与局限》一章（本质复杂度 vs 偶然复杂度） |
| M-02 | Steve McConnell | Rapid Development: Taming Wild Software Schedules | 1996 | （书籍，Microsoft Press；无稳定 URL） | 《方法的适用范围与局限》一章（十余种生命周期模型并列，体例参照） |
| M-03 | Barry Boehm、Richard Turner | Balancing Agility and Discipline: A Guide for the Perplexed | 2003 | （书籍，Addison-Wesley） | 《方法的适用范围与局限》一章（敏捷/计划驱动按规模、关键性、人员、文化、动态性五因素逐项目权衡） |

## 二、DDD — 实践者一手源

| 编号 | 作者 | 标题 | 日期 | URL | 章节 |
|------|------|------|------|-----|------|
| D-01 | Thomas Betts / InfoQ（转述 Eric Evans） | Eric Evans Encourages DDD Practitioners to Experiment with LLMs | 2024-03-18 | https://www.infoq.com/news/2024/03/Evans-ddd-experiment-llm/ | 第 1、3 章 |
| D-02 | Martin Fowler、Unmesh Joshi | LLMs and Building Abstractions | 2025-08-26 | https://martinfowler.com/articles/convo-llm-abstractions.html | 第 1、2、3 章 |
| D-04 | Nikita Golovko（Siemens） | From Prompt Spaghetti to Bounded Contexts: DDD for Agentic Codebases | 2026-02-26 | https://gitnation.com/contents/from-prompt-spaghetti-to-bounded-contexts-ddd-for-agentic-codebases | 第 2、3 章 |
| D-05 | Sebastian Sigl | Bounded Contexts as Cognitive Boundaries for AI and Humans | 2026-02-03 | https://www.sebastiansigl.com/blog/bounded-contexts-cognitive-boundaries-ai-humans/ | 第 1、2、3 章 |
| D-06 | Liu Shangqi（Thoughtworks） | Spec-Driven Development | 2025-12-10 | https://thoughtworks.medium.com/spec-driven-development-d85995a81387 | 第 4 章（亦属 SDD 类） |
| D-07 | Alireza Rahmani Khalili | Domain-Driven Design in the AI Era: From Models to Meaning | 2025-10-25 | https://nidly.substack.com/p/domain-driven-design-in-the-ai-era | 命题旁证（第 2、3、6、10 章作旁证引用，非全书地基） |
| D-08 | Java Code Geeks | DDD Was Written for a World Without LLMs | 2026-06 | https://www.javacodegeeks.com/2026/06/domain-driven-design-was-written-for-a-world-without-llms-what-happens-to-the-ubiquitous-language-when-the-model-speaks-it-better-than-your-team-does.html | 第 7、9 章（原文 403，仅取得摘要，待补全） |
| D-09 | Ozan Özkan、Önder Babur、Mark van den Brand（埃因霍温理工大学） | Domain-Driven Design in Software Development: A Systematic Literature Review on Implementation, Challenges, and Effectiveness | 2023-10 初投，2025-06-27 修订 v4 | https://arxiv.org/abs/2310.01905 | 第 3 章（适用边界：onboarding/expertise 障碍、边界粒度主观性、模式解读争议 三条困难承重，36 篇同行评审研究） |
| D-10 | Petter Holmström（Vaadin） | Domain-Driven Design Part 2: Tactical Domain-Driven Design | 2023（更新至 2024） | https://vaadin.com/blog/ddd-part-2-tactical-domain-driven-design | 第 3 章（"Not all applications are suitable for domain-driven design" 一句佐证适用范围批评，逐字已核） |

## 三、SDD — 实践者一手源

| 编号 | 作者 | 标题 | 日期 | URL | 章节 |
|------|------|------|------|-----|------|
| S-01 | Andrej Karpathy | vibe coding 原推文 | 2025-02-03 | https://x.com/karpathy/status/1886192184808149383 | 第 1、4 章（X 平台限制，依据维基百科 / Business Insider 2025-12 / arXiv 2509.12491 交叉） |
| S-02 | GitHub Blog | Spec-Driven Development with Spec Kit | 2025-09-02 | https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/ | 第 4 章 + 附录 A |
| S-03 | AWS | Introducing Kiro | 2025-07-30 | https://kiro.dev/blog/introducing-kiro/ | 第 4 章 + 附录 A |
| S-04 | agents.md（Linux Foundation Agentic AI Foundation） | AGENTS.md — A simple, open format for guiding coding agents | 2025 | https://agents.md/ | 第 4 章 + 附录 A |
| S-05 | Anthropic | Memory — Claude Code Docs | 长期 | https://code.claude.com/docs/en/memory | 第 4 章 + 附录 A |
| S-06 | Birgitta Böckeler / martinfowler.com | Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl | 2025-10 | https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html | 第 4、6 章（三层分类承重；第 6 章 steer/verify 与规格维护成本，逐字已核） |
| S-08 | Marmelab | Spec-Driven Development: The Waterfall Strikes Back | 2025-11-12 | https://marmelab.com/blog/2025/11/12/spec-driven-development-waterfall-strikes-back.html | 第 4、6、7 章（七项缺陷承重；第 4 章适用边界 mostly unusable/plan mode，第 6 章 Double Code Review，逐字已核） |
| S-09 | Yuval Yeret | Spec-driven development isn't waterfall unless you're using it that way | 2025 末 | https://yuvalyeret.com/blog/spec-driven-development-isnt-waterfall-unless-youre-using-it-that-way/ | 第 9 章 |
| S-10 | Addy Osmani | Vibe coding is not the same as AI-Assisted engineering | 2025-11-30 | https://medium.com/@addyosmani/vibe-coding-is-not-the-same-as-ai-assisted-engineering-3f81088d5b98 | 第 6 章（工作谱系承重） |
| S-11 | Gojko Adzic | Spec Driven Development — revenge of Waterfall or BDD Taken to New Level? | 2025 下半年 | https://www.linkedin.com/pulse/spec-driven-development-revenge-waterfall-bdd-taken-gojko-adzic-imquf | 第 4、9 章（LinkedIn 登录限制，仅取得搜索摘要，逐字引文待补全） |
| S-12 | Reddit r/ExperiencedDevs 等 | 规格悖论多个讨论串 | 2025 末至 2026 初 | https://www.reddit.com/r/ExperiencedDevs/ | 第 7、9 章（受 robots.txt 限制，仅取得搜索片段） |

| S-13 | Anthropic | Introducing the Model Context Protocol | 2024-11-25 | https://www.anthropic.com/news/model-context-protocol | 附录 A（MCP 上下文层条目） |
| S-14 | Model Context Protocol | 官方文档 | 长期 | https://modelcontextprotocol.io/ | 附录 A（MCP 上下文层条目） |
| S-15 | Anthropic | Donating the Model Context Protocol and establishing the Agentic AI Foundation | 2025-12 | https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation | 附录 A（MCP 捐赠 Linux Foundation 记录） |
| S-16 | Cursor | Rules — Cursor Docs | 长期 | https://cursor.com/docs/rules | 附录 A（Cursor Rules 上下文层条目） |
| S-17 | Aider | Aider — AI Pair Programming in Your Terminal | 长期 | https://aider.chat/ | 附录 A（编程助手参照） |
| S-18 | Continue | continue.dev — open-source coding agent | 长期（最终版本 2.0.0，2026 年 6 月被 Cursor 收购、仓库转只读） | https://www.continue.dev/ | 附录 A（编程助手参照） |
| S-19 | Windsurf（Codeium） | Windsurf Docs | 长期 | https://docs.windsurf.com/ | 附录 A（编程助手参照） |

注：S-07 与 D-06 同源（Thoughtworks SDD），合并引用。

## 四、TDD — 实践者一手源

| 编号 | 作者 | 标题 | 日期 | URL | 章节 |
|------|------|------|------|-----|------|
| T-01 | Kent Beck / Pragmatic Engineer | TDD, AI agents and coding with Kent Beck | 2025-06 | https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent | 第 1、5 章 |
| T-02 | Matt Pocock | My Skill Makes Claude Code GREAT At TDD | 2025-11 | https://www.aihero.dev/skill-test-driven-development-claude-code | 第 5 章 + 附录 A |
| T-02-repo | Matt Pocock | mattpocock/skills（GitHub repo） | 2025 | https://github.com/mattpocock/skills | 附录 A |
| T-03 | Richard Gall / The New Stack | Claude Code and the Art of Test-Driven Development | 2025-04 | https://thenewstack.io/claude-code-and-the-art-of-test-driven-development/ | 第 5 章 |
| T-04 | David Adamo Jr. | AI-Generated Tests are Lying to You | 2025-10 | https://davidadamojr.com/ai-generated-tests-are-lying-to-you/ | 第 7 章（tautological tests 承重） |
| T-05 | Liu et al. | e-Otter++: Agentic Software Issue Resolution with LLMs（ICSE 2026） | 2025-08 | https://arxiv.org/abs/2508.06365 | 第 5 章（63% fail-to-pass 承重） |
| T-06 | The AI Engineer | AI Agents Stack 2026 Edition | 2026-Q1 | https://theaiengineer.substack.com/p/ai-agents-stack-2026-edition | 第 1、5 章（89% vs 52% 缺口承重） |
| T-07 | monday.com engineering | Coding with Cursor? Here's Why You Still Need TDD | 2025-09 | https://engineering.monday.com/coding-with-cursor-heres-why-you-still-need-tdd/ | 第 5、6 章（80% 问题承重） |
| T-08 | Stride | The Resurgence of Test-Driven Development in the Age of Large Language Models | 2025 | https://www.stridenyc.com/blog/the-resurgence-of-test-driven-development-in-the-age-of-large-language-models | 第 5 章 |
| T-09 | Reddit r/ChatGPTCoding 等 | TDD 复兴讨论 | 2025 | https://www.reddit.com/r/ChatGPTCoding/comments/1i1tkg6/ | 第 7 章（受 robots.txt 限制，逐字引文待复核） |
| T-12 | Kent Beck | Canon TDD | 2023-12-11 | https://newsletter.kentbeck.com/p/canon-tdd | 第 5 章（探索期适用边界：TDD 以"意图已定"为前提） |
| T-13 | Martin Fowler | Eradicating Non-Determinism in Tests | 2011-04-14 | https://martinfowler.com/articles/nonDeterminism.html | 第 5 章（flaky 侵蚀确定性裁决器承重，逐字引文已核） |
| T-14 | Hamidreza Saghir | Your coding agent is under-specified | 2026-05-02 | https://hsaghir.com/blog/2026-05-02-under-specified-coding-agent/ | 第 6 章（review 成本：100% 覆盖率却不可维护、测试反馈循环加速技术债，逐字已核） |

注：T-10 / T-11 与 D-T-10 / D-T-11 合并。ContextQA 经核对为公司名而非论文，已澄清未引用。

## 五、archive.org 抓取状态

### 已取得快照（正文引用时可附 snapshot URL）

- agents.md
- kiro.dev
- martinfowler.com（含 bliki 与 Böckeler 文章）
- marmelab.com
- yuvalyeret.com
- code.claude.com
- github.blog

### 未取得快照（仅记原 URL，引用时需说明）

- ❗ X / Twitter 原推文（S-01）：平台限制，依赖二手转述
- ❗ LinkedIn Adzic 文章（S-11）：登录限制，仅取得搜索摘要
- ❗ Reddit 多条讨论串（S-12、T-09）：robots.txt 限制
- ❗ Java Code Geeks（D-08）：HTTP 403，Firecrawl 额度问题

## 六、版本漂移监控

| 工具 / 文档 | 当前锚点日期 | 下次核对建议 |
|------------|------------|------------|
| GitHub Spec Kit | 2025-09-02（首发博客） | 本书起草 3 个月后或 Spec Kit 重大版本发布时 |
| AWS Kiro | 2025-07-30（发布博客） | 本书起草 3 个月后或 Kiro 正式 GA 时 |
| AGENTS.md 约定 | 2026-06-25 抓取 | 跨厂商采纳情况有重大变化时 |
| Claude Code plan mode / skills | 2026-06-25 抓取 | Anthropic 发版周期（每月） |
| Cursor `.cursorrules` / specs | 2026-06-25 抓取 | Cursor 版本重大调整时 |
| e-Otter++ 论文 | arXiv 2508.06365（2025-08） | 论文正式发表时 |
| AI Engineer Stack Report | 2026-Q1 | 2026-Q2 / Q3 报告发布时 |
| MCP（modelcontextprotocol.io） | 2026-06-25 抓取 | AAIF 治理重大更新或协议版本升级时 |
| Cursor Rules（cursor.com/docs/rules） | 2026-06-25 抓取 | Cursor 版本重大调整时 |
| Aider（aider.chat） | 2026-06-25 核查 | 主版本发布时 |
| Continue（continue.dev） | 2026-06-25 核查（最终版本 2.0.0，已被 Cursor 收购） | 社区 fork 出现重大变化时 |
| Windsurf / Devin Desktop | 2026-06-25 抓取 | 品牌迁移完成后核对 docs.windsurf.com 新域名 |

## 七、纪律

- **不 mirror 整个外部资料**：仅摘引承重段落，引文长度控制在合理引用范围
- **archive snapshot 优先**：对易失链（X、LinkedIn、Reddit）必须用 archive.org 快照；对稳定源（github.blog、martinfowler.com）可用原 URL
- **版本锚点精确到日期**：不接受"近期"、"最近"这类模糊时间表述
- **上游发版时刷新判断**：minor 版本发布后，对照本文件判断本书哪些章节需要刷新；major 版本必须全书重新核对（呼应 `ebook-writing-guide.md` 第 5 节）

## 八、方法适用范围 —— 案例一手源（《方法的适用范围与局限》一章）

| 编号 | 作者 | 标题 | 日期 | URL | 章节 |
|------|------|------|------|-----|------|
| H-01 | Anthropic / Claude | Meet the winners of our Built with Opus 4.6 Claude Code hackathon | 2026-04-20 | https://claude.com/blog/meet-the-winners-of-our-built-with-opus-4-6-claude-code-hackathon | 《方法的适用范围与局限》一章（五名获奖者四名非职业开发者：律师 Mike Brown 的 CrossBeam、心脏科医生 Michał Nedoszytko 的 PostVisit.ai、基础设施专家 Kyeyune Kazibwe 的 TARA） |
| H-02 | Anthropic / Claude | Meet the winners of the Built with Opus 4.7 Claude Code hackathon | 2026-06-15 | https://claude.com/blog/meet-the-winners-of-built-with-opus-4-7-claude-code-hackathon | 《方法的适用范围与局限》一章（木匠之子 Benjamin Torralbo 的 MaestrIA；教师 Paula Vásquez-Henríquez 的 Maieutic，先写规格再编码 + 意图-代码比对） |
| H-03 | Anthropic / Claude | How a non-technical project manager built and shipped a stress management app with Claude Code in six weeks | 2026（日期待补） | https://claude.com/blog/how-a-non-technical-project-manager-built-and-shipped-a-stress-management-app-with-claude-code-in-six-weeks | 《方法的适用范围与局限》一章（非技术 PM 六周上线，路径不止于演示原型） |

> 上述博客为 claude.com 官方稳定源，按"稳定源可用原 URL"处理；H-03 精确日期待补。4.8 Build Day 一场获奖者均为技术背景，不支持非专业者论点，未予采用（正文作反向对照）。
