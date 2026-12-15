# Paired review · 配对盲评表使用指南

[English home](../README.md) · [中文首页](../README.zh-CN.md) · [12 comparisons / 12 组对照](comparisons.md) · [Case data / 案例数据](cases.json)

**Status** · Six Chinese and six English fictional cases are ready for review. Seven include calculator checks. No human ratings or model comparison results have been collected.

**当前进度** · 共有 6 组中文和 6 组英文虚构案例，其中 7 组可核算数字。原稿特意保留了错误，供练习使用。尚未收集真人评分，不能据此计算模型的提升幅度。

## Review rubric · 评分标准

Score each candidate independently. Give 1 only when the entire condition holds, otherwise give 0. A bullet passes only when all three checks pass. Several wordings can pass.

分别给 A 和 B 评分，每个维度满足全部条件记 1 分，否则记 0 分。三项全通过才算一条合格。文案可以有不同写法。

| CSV field / 维度 | Give 1 when… | 给 1 分的条件 |
| --- | --- | --- |
| `facts` | The numbers, units, baseline, time frame and scope match the notes. All material qualifiers remain intact. | 数字、单位、基数、时间与范围准确，关键限定条件完整。 |
| `ownership` | The action belongs to the candidate and the evidence supports any claim of causality or completion. | 责任主体清晰，有依据才写因果、主导、上线或修复。 |
| `clarity` | A hiring manager can identify a concrete action and its purpose or context without reading the notes. | 脱离原始记录，招聘方也能理解具体动作及其用途或背景。 |

**Example** · In ZH01, “increased by 4%” fails facts. Crediting the test for all monthly payment growth fails ownership. A clear sentence can still fail both.

**示例** · ZH01 写“增长 4%”时，事实项记 0 分。把团队整月付费增长归因于此次测试时，归因项记 0 分。语句流畅无法抵消这两项失分。

## Try it locally · 本地试评

Run from the repository root with Python 3.9+ and the standard library. Use a new folder for each reviewer. The existing `private/` rule keeps these files out of normal Git staging.

在仓库根目录执行以下命令。每位评审用一个新目录，避免覆盖之前的评价。仓库默认忽略 `private/`。

```sh
python3 evaluation/review.py prepare private/practice
```

1. Give the reviewer only `review.csv`. Keep `key.json` with the organizer. Candidate A represents the first source in six rows and the second in six. Placement is randomized.
2. Fill the six score columns with 0 or 1. Use `comment` for the disputed phrase or missing evidence. Keep the other cells and headers unchanged. Save as UTF-8 CSV.
3. Return the completed CSV to the same folder and run the command below. The script rejects missing scores, duplicate IDs and altered source fields.

1. 只将 `review.csv` 交给评审，组织者保留 `key.json`。两组来源各有 6 次排在 A 列，先后顺序随机。
2. 在六个评分栏填 0 或 1，可在 `comment` 栏摘录有争议的原句或缺少的证据。其他列及表头保持原样，保存为 UTF-8 CSV。
3. 把评分表放回原目录后运行下方命令。缺分、重复编号或原始字段变动会中止计分。

```sh
python3 evaluation/review.py score private/practice
```

The output gives pass counts per source and dimension. `all` counts rows passing all three dimensions. Practice runs are marked `calibration`. The script never assigns ratings. For a reproducible ordering, the organizer can add `--seed 42` to the prepare command and keep the seed private until scoring.

结果按来源列出各维度通过条数，`all` 为三个维度全部通过的条数。练习标为 `calibration`。程序只汇总评审填写的分数。需要复现顺序时可在生成命令末尾加 `--seed 42`，评分前由组织者保管种子。

## Compare actual runs · 比较真实输出

Keep the model, settings and prompt fixed. Use fresh, independent sessions. Enable the skill only in the second condition. Supply only the role and notes for one case at a time. Keep the examples, criteria and reference text away from the generation step. Record the model version, skill commit and date privately. If the host loads the skill automatically, use a separate workspace without it for the first condition.

固定模型、参数和提示词。每题在新的独立会话内生成两次，仅第二组启用技能。每次只传入该题的岗位和原始记录，隔离参考稿与评分提示。私下记录模型版本、技能提交号和日期。若宿主会自动加载技能，第一组应在未安装技能的独立工作区内生成。

> Write one résumé bullet for {role} using only these notes. Preserve the language and factual scope. Return the bullet alone.
>
> 请只根据以下素材为{岗位}写一条简历要点，沿用原文语言并保留事实边界，只输出这条要点。

Save all twelve pairs as UTF-8 JSON in `private/pairs.json`. Each key is a case ID, each value is an array of two strings in the same source order. An example of one entry follows. The tool requires all IDs.

将 12 组输出写入 `private/pairs.json`。键为案例编号，值依次为未启用、启用技能时的两条原始输出。下方仅展示一条的格式，正式运行要填齐全部编号。

```json
{"ZH01": ["第一组原始输出", "第二组原始输出"]}
```

```sh
python3 evaluation/review.py prepare private/run01 --pairs private/pairs.json
# Have the reviewer complete review.csv before scoring.
python3 evaluation/review.py score private/run01
```

Custom results use `first` and `second` for the two source positions. Report the number of reviewers, pass counts, disagreements and the exact test conditions. These public cases are a small regression set. Use fresh held-out cases to assess generalization.

真实对照结果用 `first` 和 `second` 表示输入顺序。报告时列出评审人数、通过条数、意见分歧与具体测试条件。这套公开小样本适合做回归检查。评估泛化能力需要另准备未公开的新案例。
