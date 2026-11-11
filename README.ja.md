# Evidence Skills

文献検索、研究計画、再現可能な分析、論文の初稿作成を支援する19の Agent Skills。

> **Skills のインストールに不慣れな方は [RigorMed を直接使う](https://rigormed.com/?utm_source=github&utm_medium=readme&utm_campaign=evidence_skills)**。ブラウザで文献検索、公開データの分析、論文の初稿作成ができます。

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · 日本語

| RigorMed 公式サイト | RigorMed の研究ワークスペース |
| --- | --- |
| [![RigorMed 公式サイト](assets/rigormed-homepage.png)](assets/rigormed-homepage.png) | [![RigorMed の研究ワークスペース](assets/rigormed-workspace.png)](assets/rigormed-workspace.png) |

## クイックスタート

Python 3.12–3.14 を使用します。Skill をプロジェクトにインストールし、そのプロジェクトを Codex で開いて Skill 名を指定します。他の Agent Skills 対応クライアントでは、各クライアントの手順で個別のフォルダーを取り込みます。

```sh
git clone https://github.com/TerraRoot3/evidence-skills.git
cd evidence-skills
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m evidence_skills.install search-pubmed-evidence
```

> $search-pubmed-evidence を使い、食料不安と高血圧の文献を検索してください。PMID、出典、抄録の閲覧可否を記録してください。

## NHANES の実例を再現する

PubMed と CDC の公開データを使用し、降圧薬を服用する成人における食料安全保障と血圧コントロール不良の関連を調べます。文献表、固定した計画に沿った標本調査の分析、表、フォレストプロット、Markdown の初稿と整合性監査を生成します。

[![実行結果のプレビュー。文献、フォレストプロット、初稿の結果を表示](assets/nhanes-workflow.png)](examples/nhanes/README.md)

[再現ガイド](examples/nhanes/README.md) · [文献表](examples/nhanes/reference/evidence-table.md) · [フォレストプロット](examples/nhanes/reference/forest-plot.png) · [論文初稿](examples/nhanes/reference/manuscript.md) · [監査結果](examples/nhanes/reference/audit.json)

```sh
python -m evidence_skills demo
```

研究課題に特化したテンプレートを使う再現可能な教材です。信頼区間と著者が確認すべき申告事項を残しています。

## Skill 一覧

| Skill | 成果物 |
| --- | --- |
| [search-pubmed-evidence](skills/search-pubmed-evidence/SKILL.md) | PubMed の検索式、確認済み PMID と閲覧範囲 |
| [search-clinical-trials](skills/search-clinical-trials/SKILL.md) | 試験番号、主要評価項目、結果公開の有無 |
| [retrieve-open-medical-full-text](skills/retrieve-open-medical-full-text/SKILL.md) | 公開 JATS 全文と該当箇所 |
| [synthesize-medical-evidence](skills/synthesize-medical-evidence/SKILL.md) | 文献の比較、見解の相違、研究の空白 |
| [discover-public-medical-data](skills/discover-public-medical-data/SKILL.md) | 公式データ、調査期間、重み |
| [assess-study-feasibility](skills/assess-study-feasibility/SKILL.md) | 実施可能性の判定と阻害要因 |
| [select-research-topic](skills/select-research-topic/SKILL.md) | 候補の比較と選定記録 |
| [check-ethics-readiness](skills/check-ethics-readiness/SKILL.md) | 倫理、アクセス、公開の確認表 |
| [draft-survey-association-protocol](skills/draft-survey-association-protocol/SKILL.md) | 版管理された標本調査と分析の計画 |
| [assess-survey-association-plan](skills/assess-survey-association-plan/SKILL.md) | 分析開始の条件と阻害要因 |
| [review-study-design-and-analysis-plan](skills/review-study-design-and-analysis-plan/SKILL.md) | 独立した方法論レビュー |
| [prepare-nhanes-dataset](skills/prepare-nhanes-dataset/SKILL.md) | CDC ファイル、結合キー、標本設計の検証 |
| [run-approved-survey-association-analysis](skills/run-approved-survey-association-analysis/SKILL.md) | 重み付き推定、区間、感度分析 |
| [build-publication-tables](skills/build-publication-tables/SKILL.md) | 対象者特性表と効果表 |
| [build-scientific-figures](skills/build-scientific-figures/SKILL.md) | フォレストプロットと入力データ |
| [manage-research-citations](skills/manage-research-citations/SKILL.md) | 検証済み参考文献と主張の対応 |
| [draft-survey-association-article](skills/draft-survey-association-article/SKILL.md) | 出典付きの構造化された初稿 |
| [check-reporting-guidelines](skills/check-reporting-guidelines/SKILL.md) | STROBE 項目の対応と不足 |
| [audit-survey-association-manuscript](skills/audit-survey-association-manuscript/SKILL.md) | 原稿、数値、図表、引用の整合性監査 |

## ホスト型 MCP

OAuth 対応クライアントから [RigorMed の研究用 MCP](docs/mcp.md) に接続できます。ホスト側のタスクにはアカウントとクレジットを使用します。NHANES の例はローカルで実行します。

## ライセンス

ソースを公開し、非商用利用を許可します。[非商用ライセンス](LICENSE) と [第三者に関する通知](THIRD_PARTY_NOTICES.md) を参照してください。
