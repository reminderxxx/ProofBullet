![ProofBullet — Make every bullet count.](assets/banner.png)

<p align="center">
  <a href="SKILL.md"><img src="assets/skill.svg" alt="Codex 技能"></a>
  <a href="README.md"><img src="assets/language.svg" alt="支持中文和英文"></a>
  <a href="scripts/change.py"><img src="assets/python.svg" alt="可选的指标脚本，推荐 Python 3.9 及以上"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>简体中文</b> &nbsp; / &nbsp;
  <a href="#快速开始">快速开始</a> · <a href="examples/showcase.md">五组案例</a> · <a href="#独立运行指标核算">核算指标</a>
</p>

**ProofBullet 把零散经历写成经得起面试追问的简历要点。** 给出原始记录和目标岗位，助手会核对数字、区分个人贡献和团队结果，再追问最影响结论的细节。

## 改写前后

![动态演示，核对对照组 8% 和实验组 12% 的差值，并单独记录团队付费增长](assets/demo-zh.gif)

**原始记录** · 我设计了搜索无结果页的对照测试。对照组有 8% 的用户再次搜索，实验组有 12%。这个月团队的付费用户还增长了 15%。

**简历要点** · 设计搜索无结果页对照测试。实验组二次搜索率为 12%，比对照组的 8% **高出 4 个百分点**。

付费用户增长 15% 是团队月度数据。要把它归因于这次测试，还需要看两组各自的付费表现。面试时更值得追问的是，**再次搜索的用户里，有多少人找到了想要的内容？**

## 快速开始

在目标工作区执行以下命令。如果已有同名目录，先检查其中的文件。

```sh
git clone https://github.com/reminderxxx/ProofBullet.git .agents/skills/proofbullet
```

在这个工作区新开一个 Codex 会话，粘贴下面的提示词。也可以直接把 [SKILL.md](SKILL.md) 交给助手。简历改写由宿主模型完成，核算数字时可选用 Python 脚本。

```text
用 $proofbullet 把这段经历改成一条适合产品实习的中文简历要点。
写清楚我做了什么，保留团队的使用场景，最后问一个值得补充的问题。

我整理了 2,400 条客服记录。遇到同时提到退款和物流的工单，
我按用户最后一次明确诉求归类，写了示例，供质检团队每周抽检。
```

> 针对退款与物流诉求重叠的问题，按用户最后一次明确诉求归类，整理 2,400 条客服记录及边界案例，供质检团队每周抽检。

**面试追问** · 如果用户的最后一句回复只有“好的”，你会怎样确定有效诉求？

## 改写时会核对什么

| 原始素材 | 处理方式 |
| --- | --- |
| “我们一起做上线。” | 写明自己负责的环节，以及和谁协作上线。 |
| “社群人数翻了几倍。” | 保留起止值。从 150 增至 450，增长 200%，达到原来的 3 倍。 |
| “第一次没人投稿。” | 写清投稿量从 0 份增至 42 份，省去无法计算的相对增幅。 |
| “做完后没拿到业务数据。” | 说明交付物后来由谁使用、用来完成什么任务。 |

查看[五组改写案例](examples/showcase.md)，对比同一段经历用于产品岗和运营岗时的写法。案例与动图均使用虚构素材。动图演示改写过程，实际使用时在助手对话中操作。

## 工作流程

```mermaid
flowchart TD
    A["原始记录与目标岗位"] --> B["确认个人动作与使用对象"]
    B --> C{"有可比较的数据吗？"}
    C -->|有| D["核对单位和基数"]
    C -->|无| E["写清交付物和用途"]
    D --> F["核对归因，写成简历要点"]
    E --> F
    F --> G["追问关键证据"]
```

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

## 如何评估改写质量

查看 [12 组虚构改写对照](evaluation/comparisons.md)，或用自己的两组输出[生成盲评表](evaluation/README.md)，分别评价事实、归因和表达。20 项自动化测试检查指标计算、案例数据与计分逻辑。真人评分尚未开展。

[评测指南](evaluation/README.md) · [版本记录](CHANGELOG.md)

## 维护与隐私

- [SKILL.md](SKILL.md) 负责审阅与改写，[agents/openai.yaml](agents/openai.yaml) 提供展示名称和示例指令。
- [tests/test_change.py](tests/test_change.py) 检查指标计算和非法输入。模型措辞会随上下文变化，可用案例页中的核对项人工复查。
- 提交问题或案例时请使用虚构数据，移除联系方式、原始简历、客户名称和内部业务信息。向模型发送材料前，请核对所在环境的数据处理规则。

计算脚本仅使用 Python 标准库，不调用外部 API。可在此获取 [ProofBullet 透明底标志](assets/logo.png)。

## 设计参考

[resumx/skills](https://github.com/resumx/skills) 的成果表达方式、[repo-to-resume](https://github.com/keananwongso/repo-to-resume) 对事实依据的处理，以及 [jsun969 的中英简历示例](https://gist.github.com/jsun969/2e2f0e15e5da6ff756915e4e9969fba8)。
