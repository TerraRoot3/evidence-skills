# Evidence Skills

19 个面向科研 Agent 的 Skills，从文献检索、选题和研究设计，到可复现分析和论文初稿。

> **不会安装 Skills？[直接使用 RigorMed](https://rigormed.com/?utm_source=github&utm_medium=readme&utm_campaign=evidence_skills)**，在网页里查文献、分析公开数据、写论文初稿，无需安装。

[English](README.md) · 简体中文 · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

| RigorMed 官网首页 | RigorMed 科研工作台 |
| --- | --- |
| [![RigorMed 官网首页](assets/rigormed-homepage.png)](assets/rigormed-homepage.png) | [![RigorMed 科研工作台](assets/rigormed-workspace.png)](assets/rigormed-workspace.png) |

## 快速开始

使用 Python 3.12–3.14。把单项 Skill 安装到项目后，在 Codex 中打开该项目，按名称调用。其他支持 Agent Skills 的客户端可按各自说明导入单个 Skill 目录。

```sh
git clone https://github.com/TerraRoot3/evidence-skills.git
cd evidence-skills
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m evidence_skills.install search-pubmed-evidence
```

> 使用 $search-pubmed-evidence 检索食物不安全与高血压相关文献，记录 PMID、出处及摘要可访问性。

## 复跑 NHANES 案例

案例从 PubMed 和 CDC 公开数据出发，分析服用降压药的成年人中，食物安全与血压未控制的关联。全链路生成证据表、按冻结方案执行的抽样分析、结果表、森林图、Markdown 初稿和一致性审计。

[![案例实跑产物预览，包含文献证据、森林图和初稿结果](assets/nhanes-workflow.png)](examples/nhanes/README.md)

[复跑指南](examples/nhanes/README.md) · [证据表](examples/nhanes/reference/evidence-table.md) · [森林图](examples/nhanes/reference/forest-plot.png) · [论文初稿](examples/nhanes/reference/manuscript.md) · [审计](examples/nhanes/reference/audit.json)

```sh
python -m evidence_skills demo
```

本例是使用专项稿件模板的可复现教学案例，保留置信区间和需作者补齐的声明，供研究者复核。

## Skill 目录

| Skill | 可查看的产物 |
| --- | --- |
| [search-pubmed-evidence](skills/search-pubmed-evidence/SKILL.md) | PubMed 检索式、核验过的 PMID 和访问等级 |
| [search-clinical-trials](skills/search-clinical-trials/SKILL.md) | 试验编号、主要结局及结果是否已发布 |
| [retrieve-open-medical-full-text](skills/retrieve-open-medical-full-text/SKILL.md) | 开放全文 JATS 文件及段落定位 |
| [synthesize-medical-evidence](skills/synthesize-medical-evidence/SKILL.md) | 证据对照、分歧和缺口 |
| [discover-public-medical-data](skills/discover-public-medical-data/SKILL.md) | 官方数据组件、周期与权重 |
| [assess-study-feasibility](skills/assess-study-feasibility/SKILL.md) | 可行性结论与阻断项 |
| [select-research-topic](skills/select-research-topic/SKILL.md) | 选题比较与决策记录 |
| [check-ethics-readiness](skills/check-ethics-readiness/SKILL.md) | 伦理、访问与披露清单 |
| [draft-survey-association-protocol](skills/draft-survey-association-protocol/SKILL.md) | 版本化抽样研究方案与分析计划 |
| [assess-survey-association-plan](skills/assess-survey-association-plan/SKILL.md) | 分析方案准入条件与阻断项 |
| [review-study-design-and-analysis-plan](skills/review-study-design-and-analysis-plan/SKILL.md) | 独立方法学复核 |
| [prepare-nhanes-dataset](skills/prepare-nhanes-dataset/SKILL.md) | CDC 文件、连接键和抽样设计核查 |
| [run-approved-survey-association-analysis](skills/run-approved-survey-association-analysis/SKILL.md) | 加权估计、区间及敏感性分析 |
| [build-publication-tables](skills/build-publication-tables/SKILL.md) | 样本特征表与效应表 |
| [build-scientific-figures](skills/build-scientific-figures/SKILL.md) | 森林图及分析来源 |
| [manage-research-citations](skills/manage-research-citations/SKILL.md) | 参考文献和论点出处对应 |
| [draft-survey-association-article](skills/draft-survey-association-article/SKILL.md) | 附来源的结构化初稿 |
| [check-reporting-guidelines](skills/check-reporting-guidelines/SKILL.md) | STROBE 条目定位和待补项 |
| [audit-survey-association-manuscript](skills/audit-survey-association-manuscript/SKILL.md) | 数字、图表、引用和初稿一致性审计 |

## 托管 MCP

支持 OAuth 的客户端可接入 [RigorMed 托管科研 MCP](docs/mcp.md)。托管任务使用平台账号及积分。NHANES 案例在本地运行。

## 许可

源码公开，限非商业使用。详见 [非商业许可](LICENSE) 和 [第三方声明](THIRD_PARTY_NOTICES.md)。
