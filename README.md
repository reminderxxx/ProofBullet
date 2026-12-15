![ProofBullet — Make every bullet count.](assets/banner.png)

<p align="center">
  <a href="SKILL.md"><img src="assets/skill.svg" alt="Agent Skill for Codex"></a>
  <a href="README.zh-CN.md"><img src="assets/language.svg" alt="English and Chinese"></a>
  <a href="scripts/change.py"><img src="assets/python.svg" alt="Python 3.9+ for the optional calculator"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> &nbsp; / &nbsp;
  <a href="#quick-start">Quick start</a> · <a href="examples/showcase.en.md">Five examples</a> · <a href="#check-the-numbers">Calculator</a>
</p>

**ProofBullet turns rough notes into résumé bullets you can defend in an interview.** Give your agent a few facts and a target role. It checks the numbers, separates your work from team results and asks about the one missing detail that could change the claim.

## Before and after

![Animated example showing an 8% control rate, a 12% test rate and a separate team metric](assets/demo-en.gif)

**Before** · “I designed a test for searches with no results. Retry rates were 8% in the control group and 12% in the test group. Our team had 15% more paying users that month.”

**After** · Designed a test of the no-results page. The retry rate was **4 percentage points higher** in the test group than in the control group (12% vs. 8%).

The 15% figure covers the whole team. To connect it to this test, you would need payment data for each group. A useful interview question remains **“How many people found what they needed on the second try?”**

## Quick start

From the workspace where you want to use the skill, clone it into a new directory.

```sh
git clone https://github.com/reminderxxx/ProofBullet.git .agents/skills/proofbullet
```

Open a new Codex session in that workspace and try this prompt. You can also give [SKILL.md](SKILL.md) directly to an assistant. The host model writes the bullet. Python is optional for the arithmetic check.

```text
Use $proofbullet to write one English résumé bullet for a product internship.
Keep my contribution separate from the team's results. Ask one follow-up question.

I reviewed 2,400 support tickets. When a ticket mentioned both a refund and
a delivery issue, I used the customer's last explicit request to classify it.
I documented examples for the QA team's weekly review.
```

> Reviewed 2,400 support tickets. Used the customer's last explicit request to classify tickets involving both refunds and delivery issues, and documented examples for weekly QA reviews.

**Follow-up** · How did you classify a ticket when the customer’s final reply was just “OK”?

## What the skill checks

| In your notes | In the rewrite |
| --- | --- |
| “We shipped it.” | Name the step you owned and who helped you ship it. |
| “Membership tripled.” | Keep the endpoints. Going from 150 to 450 means 200% growth. |
| “We started at zero.” | Report the count, such as 0 to 42 submissions. |
| “Nobody measured the impact.” | Say who used the deliverable and what they used it for. |

See [five worked examples](examples/showcase.en.md), including two ways to describe the same project for product and operations roles. All examples and animations use fictional data. The animations illustrate the editing process. The skill runs inside your agent.

## How it works

```mermaid
flowchart TD
    A["Notes and target role"] --> B["Identify your work and its users"]
    B --> C{"Comparable numbers?"}
    C -->|Yes| D["Check units and baseline"]
    C -->|No| E["Describe the deliverable and its use"]
    D --> F["Check attribution and draft the bullet"]
    E --> F
    F --> G["Ask about missing evidence"]
```

## Check the numbers

The [calculator](scripts/change.py) runs independently with the Python standard library. From the repository root, try the following commands.

```sh
python3 scripts/change.py 8 12 --rate
python3 scripts/change.py 150 450
python3 scripts/change.py 0 42
python3 -m unittest discover -s tests -v
```

| Input | How to read the result |
| --- | --- |
| `8 12 --rate` | 8% to 12% is a difference of 4 percentage points, or 50% relative to 8%. |
| `150 450` | The count rose by 300 to 3 times the original value. |
| `0 42` | The count rose by 42. Relative growth is undefined. |

The CLI prints Chinese text. With `--rate`, use values from 0 to 100, so `8` means 8%. A nonpositive baseline or a negative final value yields only the endpoints and the difference. The calculator cannot establish causality or statistical significance.

## How to evaluate a rewrite

Compare [12 fictional draft and revision pairs](evaluation/comparisons.md) or [run a blinded review](evaluation/README.md) with your own outputs. Score facts, ownership and clarity separately. The 20 automated tests check the calculator, fixtures and scoring logic. Human ratings have yet to be collected.

[Review guide](evaluation/README.md) · [Changelog](CHANGELOG.md)

## Privacy and project files

Use fictional or anonymized records in public issues. Remove contact details, client names and internal metrics before sharing. Check your host model’s data settings before pasting personal material. The calculator makes no network calls.

[Skill instructions](SKILL.md) · [Agent metadata](agents/openai.yaml) · [Tests](tests/test_change.py) · [Logo](assets/logo.png)

**Inspiration** · [resumx/skills](https://github.com/resumx/skills) · [repo-to-resume](https://github.com/keananwongso/repo-to-resume) · [jsun969’s bilingual résumé](https://gist.github.com/jsun969/2e2f0e15e5da6ff756915e4e9969fba8)
