![Ye-skill · Engineering manuscripts, figures and reviewer replies](assets/readme/cover.svg)

<p align="center">
  English &nbsp; / &nbsp; <a href="README.zh-CN.md">简体中文</a>
</p>

# Ye-skill

**A bilingual Codex skill for engineering papers.** Turn notes into a Methods section, revise a result against its evidence, design a figure, or answer a reviewer. Discuss the work in Chinese or English. Keep the manuscript in its original language unless you request a translation.

[Download the skill](https://github.com/BoyaoPeng0309/Ye-skill/releases/latest/download/ye-skill.zip) &nbsp;·&nbsp; [Install](#install) &nbsp;·&nbsp; [Try an example](#try-an-example) &nbsp;·&nbsp; [Writing guides](#writing-guides) &nbsp;·&nbsp; [中文说明](README.zh-CN.md)

## Try an example

A transit agency tests signal priority. Buses get through sooner in peak traffic. Can the paper claim that the whole intersection runs better? Try this fictional example in a new chat.

```text
$ye-skill
Revise the Results paragraph below and draft a two-sentence reply to a reviewer.
The reviewer asks whether priority reduced delay across the intersection.

Draft
Our innovative signal strategy dramatically improves traffic flow.

Mean delay in seconds                 Fixed    Priority
Buses, off-peak                         18          18
Buses, peak                             36          24
Cross-street vehicles, off-peak         11          11
Cross-street vehicles, peak             14          19

Vehicle counts and uncertainty estimates are unavailable.
Keep the comparison descriptive. Return English prose only.
```

**Results**

> At peak demand, mean bus delay fell from 36 to 24 s with signal priority. Mean delay on the cross street rose from 14 to 19 s. Off-peak means were unchanged for both groups.

**Reply to the reviewer**

> The intersection-wide change remains unknown because the vehicle counts needed to weight the two groups are unavailable. At peak demand, buses saved 12 s on average while cross-street vehicles waited 5 s longer.

The two differences describe separate groups. Subtracting 5 from 12 would give each group equal influence regardless of traffic volume. The [results guide](skills/ye-skill/references/results.md) explains how to handle that distinction.

## From study design to evidence

### 01 &nbsp; Show the decision

![Schematic intersection and two signal plans with one bus arriving at 10 seconds](skills/ye-skill/references/style-examples/design.svg)

In this illustrative cycle the bus reaches the intersection 10 s after green begins. The fixed phase has ended. With priority, three seconds of green remain. The schematic explains the rule. The group means above describe separate, fictional observations.

[Editable SVG](skills/ye-skill/references/style-examples/design.svg) &nbsp;·&nbsp; [Figure design](skills/ye-skill/references/figure.md)

### 02 &nbsp; Show the trade-off

![Paired means show lower bus delay and higher cross-street delay at peak demand](skills/ye-skill/references/style-examples/delay.svg)

A shared axis makes the directions and magnitudes easy to compare. The overlapping markers retain the two off-peak comparisons. Without a measure of uncertainty, the chart shows means alone.

[Editable SVG](skills/ye-skill/references/style-examples/delay.svg) &nbsp;·&nbsp; [Table alternative](skills/ye-skill/references/style-examples/comparison.svg) &nbsp;·&nbsp; [19 layout patterns](skills/ye-skill/references/visual-style.md)

## Writing guides

| Starting material | Useful request |
|---|---|
| [Title and abstract](skills/ye-skill/references/framing.md) | Keep one decisive result and its boundary. Check the title against it. |
| [Introduction](skills/ye-skill/references/introduction.md) and [related work](skills/ye-skill/references/related-work.md) | Match each gap to the comparison that can resolve it. Keep citations beside the claims they support. |
| [Methods](skills/ye-skill/references/methods.md) | Trace one update from observation to action. Separate fixed inputs from decisions made again. |
| [Language](skills/ye-skill/references/language.md) and [revision](skills/ye-skill/references/revision.md) | Rewrite only this paragraph. Preserve the approved opening, equations and citation keys. |
| [Figures and tables](skills/ye-skill/references/figures-tables.md) | Check the units, denominator, panel order and caption against the text. |
| [Response letter](skills/ye-skill/references/response.md) | Answer the question first. Cite only changes visible in the revised manuscript. |
| [Technical explanation](skills/ye-skill/references/explanations.md) | Explain this equation in Chinese for a two-minute presentation. |

<details>
<summary><strong>Three prompts for your own draft</strong></summary>

```text
$ye-skill Compare the opening question and the final claim. Identify the
missing evidence and suggest the smallest repair. Do not edit the file.
```

```text
$ye-skill Deeply revise the English Results section. Keep the approved
first paragraph. Preserve all signs, units, confidence intervals and citations.
```

```text
$ye-skill Plan a two-panel figure using my case and aggregate data.
Name the common reference and what each panel adds. Wait before drawing.
```

</details>

## Install

**With Codex** &nbsp; Paste this request in a chat with the skill installer available.

```text
Install the Codex skill from https://github.com/BoyaoPeng0309/Ye-skill at skills/ye-skill using $skill-installer.
```

**Manually** &nbsp; [Download ye-skill.zip](https://github.com/BoyaoPeng0309/Ye-skill/releases/latest/download/ye-skill.zip) and extract the inner `ye-skill` directory into your personal skills folder. The default layout is `~/.agents/skills/ye-skill/SKILL.md`. On Windows the same folder is under `%USERPROFILE%\.agents\skills`. If you already have a customized copy, keep a backup before replacing it. Open a new session and invoke `$ye-skill`.

The [skill folder](skills/ye-skill) is self-contained. Writing requires no additional packages. The [Matplotlib styles and LaTeX macros](skills/ye-skill/assets) are optional. The skill works from supplied evidence. It does not run experiments or certify results. See the [editorial checks](tests/README.md) for sample acceptance criteria.

## Credits and license

Adapted from [Mobility Manuscripts](https://github.com/alnyuan2512137-afk/Mobility-Manuscripts) under the [MIT License](LICENSE). This edition adds bilingual editorial guidance, reviewer replies, case analysis, plotting styles and original editable examples. All demonstration data are fictional.
