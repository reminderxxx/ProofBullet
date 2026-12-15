# ProofBullet 用例集

[返回中文首页](../README.zh-CN.md) · [English](showcase.en.md) · [查看规则](../SKILL.md)

所有人物、数字与场景均为虚构。把每条原始记录单独交给助手，用核对项检查结果。措辞可以变化，事实边界保持一致。

## 1. 从整理数据到制定规则

**输入**

> 我整理了 2,400 条客服记录。遇到同时提到退款和物流的工单，我提出按用户最后一次明确诉求归类，写了示例，质检每周抽样时用。

**AI 产品岗**

> 针对退款与物流诉求重叠的问题，制定按用户最后一次明确诉求分类的规则，整理 2,400 条客服记录及边界案例，供质检团队每周抽检。

**运营岗**

> 按退款、物流等问题整理 2,400 条客服记录，补充多诉求工单的归类示例，供质检团队按类别开展每周抽检。

**核对**　两版都保留了分类依据或使用场景。没有新增模型训练、平台搭建或错误率下降等事实。

**面试追问**　如果用户最后一次回复只有“好的”，你会怎样确定有效诉求？

## 2. 把实验结果和业务表现分开

**输入**

> 目标是让用户在搜索无结果后继续尝试。我独立设计对照测试，与研发上线。对照组二次搜索率 8%，实验组 12%。当月团队付费用户增长 15%。复测清单后来用过一次。

**改写**

- 独立设计搜索无结果页对照测试，与研发协作上线。实验组二次搜索率达到 12%，比对照组高 4 个百分点。
- 编写复测清单，团队已在一次后续测试中复用。

**核对**　相对差为 50%，绝对差为 4 个百分点。付费用户增长是团队月度数据。缺少实验分组对应的付费数据，不将其归因于本次测试。

**面试追问**　用户再次搜索后有没有得到有效结果？什么指标能补充说明这一点？

## 3. 一项数字更正与一次零基数

**输入**

> 上次写错了，社群人数从 150 到 450。第一场活动没有投稿，第二场有 42 份。我负责两次征集的文案。

**改写**

> 负责两场社群活动的征集文案，投稿量由首场 0 份增至第二场 42 份。运营期间社群人数由 150 增至 450，增长 200%。

**核对**　社群规模增至原来的 3 倍。零基数不计算相对增幅。没有把全部增长归功于文案。

## 4. English product analytics

**Input**

> I drafted a troubleshooting guide. Four colleagues used it during onboarding. Median setup time fell from 80 to 60 minutes across two cohorts. The second cohort also received a new starter kit.

**Rewrite**

> Wrote a troubleshooting guide used by four colleagues during onboarding. Median setup time was 25% lower in the second cohort, which also received a new starter kit.

**Check**　The comparison names both cohorts and preserves a competing explanation. Avoid claiming that the guide alone cut setup time by 25%.

**Interview question**　How would you separate the effect of the starter kit from the effect of the guide?

## 5. 当素材不足时

**输入**

> 我参加了两次需求会，整理了会议纪要。帮我写成主导产品从零到一。

**改写**

> 参与两次产品需求讨论，整理会议纪要。

**核对**　没有推断负责产品规划、上线或验收。需要补充的关键信息是会议中提出过什么具体建议，以及哪项建议最终被采用。
