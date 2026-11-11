# Evidence Skills

19 項面向科研 Agent 的 Skills，涵蓋文獻檢索、選題、研究設計、可重現分析與論文初稿。

> **不熟悉 Skills 安裝？[直接使用 RigorMed](https://rigormed.com/?utm_source=github&utm_medium=readme&utm_campaign=evidence_skills)**，在網頁搜尋文獻、分析公開資料與撰寫論文初稿，免安裝。

[English](README.md) · [简体中文](README.zh-CN.md) · 繁體中文 · [日本語](README.ja.md)

| RigorMed 官網首頁 | RigorMed 科研工作區 |
| --- | --- |
| [![RigorMed 官網首頁](assets/rigormed-homepage.png)](assets/rigormed-homepage.png) | [![RigorMed 科研工作區](assets/rigormed-workspace.png)](assets/rigormed-workspace.png) |

## 快速開始

使用 Python 3.12–3.14。將單項 Skill 安裝到專案後，在 Codex 開啟該專案，按名稱呼叫。其他支援 Agent Skills 的用戶端可依各自說明匯入單個 Skill 資料夾。

```sh
git clone https://github.com/TerraRoot3/evidence-skills.git
cd evidence-skills
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m evidence_skills.install search-pubmed-evidence
```

> 使用 $search-pubmed-evidence 搜尋糧食不安全與高血壓的文獻，記錄 PMID、出處與摘要存取狀態。

## 重現 NHANES 範例

範例使用 PubMed 與 CDC 公開資料，研究服用降血壓藥物的成人中，糧食安全與血壓控制不佳的關聯。流程產出證據表、依固定方案執行的抽樣分析、表格、森林圖、Markdown 初稿與一致性稽核。

[![範例實跑成果預覽，包含文獻證據、森林圖與初稿結果](assets/nhanes-workflow.png)](examples/nhanes/README.md)

[重現指南](examples/nhanes/README.md) · [證據表](examples/nhanes/reference/evidence-table.md) · [森林圖](examples/nhanes/reference/forest-plot.png) · [論文初稿](examples/nhanes/reference/manuscript.md) · [稽核](examples/nhanes/reference/audit.json)

```sh
python -m evidence_skills demo
```

這是使用專題稿件範本的可重現教學範例。信賴區間與待作者補齊的聲明皆保留供研究者查核。

## Skill 目錄

| Skill | 產出 |
| --- | --- |
| [search-pubmed-evidence](skills/search-pubmed-evidence/SKILL.md) | PubMed 查詢式、核實的 PMID 與存取等級 |
| [search-clinical-trials](skills/search-clinical-trials/SKILL.md) | 試驗編號、主要結果指標與結果發布狀態 |
| [retrieve-open-medical-full-text](skills/retrieve-open-medical-full-text/SKILL.md) | 開放全文 JATS 與段落位置 |
| [synthesize-medical-evidence](skills/synthesize-medical-evidence/SKILL.md) | 證據比較、分歧與缺口 |
| [discover-public-medical-data](skills/discover-public-medical-data/SKILL.md) | 官方資料元件、週期與權重 |
| [assess-study-feasibility](skills/assess-study-feasibility/SKILL.md) | 可行性結論與阻礙 |
| [select-research-topic](skills/select-research-topic/SKILL.md) | 選題比較與決策紀錄 |
| [check-ethics-readiness](skills/check-ethics-readiness/SKILL.md) | 倫理、存取與揭露清單 |
| [draft-survey-association-protocol](skills/draft-survey-association-protocol/SKILL.md) | 版本化抽樣研究計畫及分析方案 |
| [assess-survey-association-plan](skills/assess-survey-association-plan/SKILL.md) | 分析方案準入條件與阻礙 |
| [review-study-design-and-analysis-plan](skills/review-study-design-and-analysis-plan/SKILL.md) | 獨立方法學審查 |
| [prepare-nhanes-dataset](skills/prepare-nhanes-dataset/SKILL.md) | CDC 檔案、連接鍵與抽樣設計查核 |
| [run-approved-survey-association-analysis](skills/run-approved-survey-association-analysis/SKILL.md) | 加權估計、區間與敏感度分析 |
| [build-publication-tables](skills/build-publication-tables/SKILL.md) | 樣本特徵表與效應表 |
| [build-scientific-figures](skills/build-scientific-figures/SKILL.md) | 森林圖及來源資料 |
| [manage-research-citations](skills/manage-research-citations/SKILL.md) | 參考文獻與論點出處對應 |
| [draft-survey-association-article](skills/draft-survey-association-article/SKILL.md) | 附來源的結構化初稿 |
| [check-reporting-guidelines](skills/check-reporting-guidelines/SKILL.md) | STROBE 項目對應與待補內容 |
| [audit-survey-association-manuscript](skills/audit-survey-association-manuscript/SKILL.md) | 數字、圖表、引文與初稿一致性稽核 |

## 託管 MCP

支援 OAuth 的用戶端可連接 [RigorMed 託管科研 MCP](docs/mcp.md)。託管任務使用平台帳號及點數。NHANES 範例在本機執行。

## 授權

原始碼公開，限非商業用途。參閱 [非商業授權](LICENSE) 與 [第三方聲明](THIRD_PARTY_NOTICES.md)。
