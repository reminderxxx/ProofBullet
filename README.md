# ProofBullet

**让简历上的每个数字，都能经得起下一句追问。**

A bilingual résumé editing skill for AI agents. Turn rough notes into concise, evidence-backed bullets and check the math behind growth claims.

[看改写案例](examples/showcase.md) · [查看技能规则](SKILL.md) · [核算指标](scripts/change.py) · [English quick start](#english-quick-start)

## 30 秒看懂

> 我整理了 2,400 条客服记录，给退款和物流问题定了分类规则。质检每周用它来抽样。能不能写成搭建智能客服平台？

**建议放进简历**

> 为 2,400 条客服记录制定退款、物流等问题的分类规则，整理分类型样本，供质检团队每周抽检。

**为什么这样写**

分类规则、样本规模和使用频率都可以追问。平台开发、模型训练和准确率提升仍需另外的依据。若申请 AI 产品岗，可以继续补充一个真实的分类冲突和解决方式，说明你如何做产品判断。

## 适用场景

| 原始素材 | ProofBullet 的处理 |
| --- | --- |
| “关注人数从 150 涨到 450” | 保留起止值，写增长 200% 或增至原来的 3 倍 |
| “转化率从 8% 到 12%” | 区分提升 4 个百分点与相对增长 50% |
| “我设计实验，销售额也涨了” | 区分个人工作、同期团队结果与可证明的增量 |
| “只有交付物，没拿到业务数据” | 写明交付对象、具体用途与复用场景，不补造数字 |

以上及案例页均使用虚构素材。查看 [中英双语示例与面试追问](examples/showcase.md)。

## 快速开始

在支持目录式 Agent Skills 的环境中，将本项目放进对应的技能目录，文件夹命名为 `proofbullet`。例如，使用本地 Codex 时可在目标工作区执行下面的命令。已有同名目录时先检查其内容。

```sh
git clone https://github.com/reminderxxx/ProofBullet.git .agents/skills/proofbullet
```

也可直接把 [SKILL.md](SKILL.md) 作为编辑要求交给助手。改写依赖宿主模型，计算脚本只使用 Python 标准库，不调用外部 API。

```text
用 $proofbullet 把下面这段经历改成适合 AI 产品实习的两条简历要点。
每条控制在 80 字内。区分我的工作和团队指标，最后问一个最值得补充的问题。

我独立设计了搜索无结果页的对照测试，和工程师一起上线。
实验组二次搜索率 12%，对照组 8%。当月团队付费用户多了 15%。
我把测试过程做成复测清单，下一次发版时同事用过。
```

**参考输出**

- 独立设计搜索无结果页对照测试，与工程师协作上线。实验组二次搜索率为 12%，较对照组高 4 个百分点。
- 将测试步骤整理成复测清单，供团队在下一次发版时复用。

最值得补充的问题是二次搜索后有多少人找到了目标内容。二次搜索率只能说明再次尝试的比例。团队月度付费用户的变化也需要额外证据才能归因到这个实验。

## 独立运行指标核算

在项目根目录运行，推荐 Python 3.9 或更高版本。

```sh
python3 scripts/change.py 150 450
python3 scripts/change.py 8 12 --rate
python3 scripts/change.py 0 42
python3 -m unittest discover -s tests -v
```

```text
150 → 450，变化 300，相对变化 200%，终值为原值的 3 倍
8% → 12%，变化 4 个百分点，相对变化 50%，终值为原值的 1.5 倍
0 → 42，变化 42
```

`--rate` 接收 0 到 100 的百分数值，输入 8 表示 8%。基数小于或等于零或终值为负时仅报告差额。脚本不判断分组是否合理、样本是否充分或因果关系是否成立。

## 维护与隐私

- [SKILL.md](SKILL.md) 负责审阅与改写，[agents/openai.yaml](agents/openai.yaml) 提供展示名称和示例指令。
- [tests/test_change.py](tests/test_change.py) 检查指标计算和非法输入。模型措辞会随上下文变化，可用案例页中的核对项人工复查。
- 提交问题或案例时请使用虚构数据，移除联系方式、原始简历、客户名称和内部业务信息。向模型发送材料前，请核对所在环境的数据处理规则。

## English quick start

Load the folder as an agent skill named `proofbullet`, or give the agent [these instructions](SKILL.md). Try the following prompt.

> Use $proofbullet to turn my notes into two English product résumé bullets. Separate my contribution from team outcomes. Keep the original denominator and flag any claim that needs evidence.

See [the English example](examples/showcase.md#4-english-product-analytics) for an input, a rewrite and a follow-up question. For a standalone percentage check, run `python3 scripts/change.py 8 12 --rate`. The CLI prints its results in Chinese.

## 设计参考

[resumx/skills](https://github.com/resumx/skills) 的成果表达方式、[repo-to-resume](https://github.com/keananwongso/repo-to-resume) 对事实依据的处理，以及 [jsun969 的中英简历示例](https://gist.github.com/jsun969/2e2f0e15e5da6ff756915e4e9969fba8)。
