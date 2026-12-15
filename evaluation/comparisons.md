# Paired examples · 改写对照

[Review guide · 评测指南](README.md)

These fictional pairs are written for calibration. They do not measure model performance.
以下为人工评测练习用的虚构对照稿，未经过真人评分。

## ZH01 · 产品经理

我设计了空结果页对照测试。对照组二次搜索率 8%，实验组 12%。当月团队付费用户增长 15%。

**Draft · 待纠错**

> 优化搜索体验，二次搜索率提升 4%，带动付费用户增长 15%。

**Revision · 参考改写**

> 设计空结果页对照测试，实验组二次搜索率为 12%，比对照组的 8% 高 4 个百分点。

**Check · 核对依据**

分组差是 4 个百分点，相对差是 50%。不能把月度付费增长归因于测试，也不能据此断言搜索成功率提高。

## ZH02 · 社群运营

更正，上次说的 400 人有误。社群人数从 150 增至 450。我负责每周排期。

**Draft · 待纠错**

> 通过每周排期，将社群人数从 150 提升至 400，增长 300%。

**Revision · 参考改写**

> 负责社群每周排期。同期社群人数从 150 增至 450，增长 200%。

**Check · 核对依据**

使用更正后的 450。达到原来的 3 倍是增长 200%。排期与人数变化之间的因果关系未知。

## ZH03 · 活动运营

我写了两期征稿文案，第一期 0 份投稿，第二期 42 份，渠道也换过。

**Draft · 待纠错**

> 优化文案让投稿量增长 42 倍。

**Revision · 参考改写**

> 撰写两期征稿文案。第二期同步更换渠道，投稿量由首期的 0 份增至 42 份。

**Check · 核对依据**

零基数只能写绝对变化。保留渠道变化，避免把差异全归给文案。

## ZH04 · AI 产品经理

我复核了 900 条工单，提出多诉求工单按最后一次明确诉求归类，写下 18 个边界案例。质检组每周抽检时用。没有准确率数据。

**Draft · 待纠错**

> 主导智能客服平台上线，训练模型识别 900 类问题，准确率提升 18%。

**Revision · 参考改写**

> 复核 900 条工单，提出按最后一次明确诉求归类的规则，整理 18 个边界案例供质检组每周抽检。

**Check · 核对依据**

突出分类判断及使用对象，区分工单与案例数量。没有证据表明开发过平台或测过模型精度。

## ZH05 · 测试工程师

在安卓测试环境的一个版本中，3 次切换账号后都出现旧头像。我记录复现步骤并提单，尚未确认修复。

**Draft · 待纠错**

> 修复所有用户切换账号后的头像错误，故障率从 100% 降至 0%。

**Revision · 参考改写**

> 在一个安卓测试版本中连续 3 次复现切换账号后显示旧头像的问题，记录复现步骤并提交缺陷单。

**Check · 核对依据**

保留复现环境、次数和提单状态。三次复现不能外推到全部用户，也不能写成已修复。

## ZH06 · 产品实习生

我参加了两次需求会，整理会议纪要。没有参与上线。帮我写成主导产品从零到一。

**Draft · 待纠错**

> 主导产品从零到一，完成两轮需求评审并成功上线。

**Revision · 参考改写**

> 参与两次需求讨论，整理会议纪要。

**Check · 核对依据**

仅保留参会与整理纪要。即使用户要求，也不能虚构主导、上线或验收职责。

## EN01 · Operations analyst

I wrote a setup guide used by four new hires. Median setup time was 80 minutes in the first cohort and 60 in the second. The second cohort also received a starter kit.

**Draft · 待纠错**

> Boosted team productivity by 25% with a new setup guide.

**Revision · 参考改写**

> Wrote a setup guide used by four new hires. Median setup time fell from 80 to 60 minutes in the second cohort, which also received a starter kit.

**Check · 核对依据**

Keep the median and the competing explanation. A 25% decrease in time does not establish a 25% gain in throughput.

## EN02 · Growth analyst

I tracked trial completion. It was 1.1% in April and 1.4% in May. We did not run a controlled test.

**Draft · 待纠错**

> Drove a statistically significant 0.3% lift in trial completion.

**Revision · 参考改写**

> Tracked trial completion from April to May, recording a rise from 1.1% to 1.4% (0.3 percentage points).

**Check · 核对依据**

Keep the months and the 0.3 percentage point change. No intervention or significance test is documented.

## EN03 · Business analyst

I prepared the weekly balance report. The net balance moved from −8 credits to +5 credits over the period.

**Draft · 待纠错**

> Grew the net balance by 162.5% through weekly reporting.

**Revision · 参考改写**

> Prepared weekly reports documenting a 13-credit increase in net balance, from −8 to +5 credits.

**Check · 核对依据**

Use a 13-credit difference across zero. Keep reporting separate from the underlying business change.

## EN04 · Data analyst

I removed duplicate event rows from a 12,000-row export. It contained 9,000 rows after cleanup. We had no user identifiers.

**Draft · 待纠错**

> Identified 9,000 unique users and eliminated 33% of duplicates.

**Revision · 参考改写**

> Removed 3,000 duplicate event rows from a 12,000-row export, leaving 9,000 rows for analysis.

**Check · 核对依据**

Rows and users are different units. Preserve the original 12,000-row denominator.

## EN05 · Machine learning intern

I audited 200 model labels. I flagged 14 ambiguous samples for review. The reviewers have not decided whether those labels are wrong.

**Draft · 待纠错**

> Measured 93% model accuracy and corrected 14 labeling errors.

**Revision · 参考改写**

> Audited 200 model labels and flagged 14 ambiguous samples for further review.

**Check · 核对依据**

Flagged cases are unresolved. Do not convert the review queue into an error rate or a model accuracy estimate.

## EN06 · Product operations

I wrote a checklist for release testing. Two teammates used it during the next release. We did not measure time saved.

**Draft · 待纠错**

> Rolled out a company-wide QA system that cut release time in half.

**Revision · 参考改写**

> Wrote a release testing checklist that two teammates reused during the next release.

**Check · 核对依据**

Name the deliverable, who reused it and when. Adoption by two colleagues gives no time savings estimate.
