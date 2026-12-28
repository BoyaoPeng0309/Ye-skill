![Ye-skill · Engineering manuscripts, figures and reviewer replies](assets/readme/cover.svg)

<p align="center">
  English &nbsp; / &nbsp; <a href="README.zh-CN.md">简体中文</a>
</p>

**Ye-skill** helps engineering researchers turn notes into manuscripts, revise claims against data and answer reviewers. Discuss the argument in Chinese or English and keep the draft in its original language.

<p align="center"><a href="#case">🚗 Case</a> &nbsp; · &nbsp; <a href="#try">⚡ Try it</a> &nbsp; · &nbsp; <a href="#gallery">🎨 Figures</a> &nbsp; · &nbsp; <a href="#edit">✍️ Revision</a> &nbsp; · &nbsp; <a href="#toolbox">🧰 Guides</a> &nbsp; · &nbsp; <a href="#install">📦 Install</a></p>

<a name="case"></a>

## 🚗 Would four frames help when a car cuts in?

Two end-to-end driving policies start from the same scene. One sees the current frame. The other also sees the previous three. **Which collisions disappear, and which ones appear for the first time?**

> All scenes, counts and trajectories below are fictional writing examples. No simulator was run.

![A car merges 10.5 m ahead. The one-frame policy has 12 collisions and the four-frame policy has 7.](skills/ye-skill/references/style-examples/cut-in.svg)

[✎ Editable SVG](skills/ye-skill/references/style-examples/cut-in.svg) &nbsp;·&nbsp; [Case notes and data](skills/ye-skill/references/style-examples/case.md) · [Download Ye-skill](https://github.com/BoyaoPeng0309/Ye-skill/releases/latest/download/ye-skill.zip)

<a name="try"></a>

## ⚡ Turn notes into a Methods paragraph

Paste this in a new session after installation. Everything needed for the task is in the prompt.

```text
$ye-skill
Draft one Methods paragraph and one Results paragraph in English.
Use these fictional notes. Identify one claim the data cannot support.

100 paired cut-ins. Match the starting scene and camera history.
At lane-change completion, start ego control. The lead follows a script.
One policy sees the latest front RGB frame, the other the latest four.
At 10 Hz, each outputs steering, throttle and brake. Apply for 0.1 s.
Render the next frame from the updated ego pose.
Stop at first contact with the lead or 2 s, including contact at 2 s.

Initial gap       Both hit   One only   Four only   Neither
Under 12 m            3          7          2          38
At least 12 m         1          1          1          47
```

**Methods · One control step**

> We evaluated two end-to-end policies in 100 paired cut-in scenarios. Each pair shared the same initial scene and camera history. Ego control began when the lead vehicle completed its lane change. The lead vehicle followed a scripted trajectory. At 10 Hz, each policy mapped either the latest front RGB image or the four most recent images to steering, throttle and brake commands. The simulator applied each command for 0.1 s and rendered the next image from the updated ego pose. Each run ended at first contact or after 2 s. Contacts at 2 s were included.

<a name="gallery"></a>

## 🎨 Four figures for four different questions

### 01 &nbsp; What closes the loop?

![Camera frames feed the policy, which changes the vehicle pose and the next rendered view.](skills/ye-skill/references/style-examples/design.svg)

[✎ Editable SVG](skills/ye-skill/references/style-examples/design.svg) &nbsp;·&nbsp; [Methods guide](skills/ye-skill/references/methods.md)

Follow the return arrow. Steering and braking change the next image the ego vehicle sees. The lead vehicle follows its script throughout. A claim that surrounding traffic reacts to the ego would require a different design.

### 02 &nbsp; What happened in those two seconds?

![Matched snapshots and speed traces. One run ends in contact and the other retains 4.8 m.](skills/ye-skill/references/style-examples/rollout.svg)

[✎ Editable SVG](skills/ye-skill/references/style-examples/rollout.svg) &nbsp;·&nbsp; [Trace CSV](skills/ye-skill/references/style-examples/trace.csv) · [Figure design](skills/ye-skill/references/figure.md)

The lead car travels at 8 m/s. Both ego vehicles start at 14 m/s. The four-frame policy begins braking 0.8 s earlier in this example. **When did it detect the other vehicle?** The speed traces cannot answer that question.

<details>
<summary><strong>🧮 Check the final clearance</strong></summary>

The initial closing speed is 6 m/s. The four-frame policy closes 1.2 m in 0.2 s. Over the next 1.5 s, the closing speed decreases linearly to zero, consuming another 4.5 m. The remaining gap is 10.5 − 1.2 − 4.5 = 4.8 m.

</details>

### 03 &nbsp; Did only five scenarios change?

![Eight pairs have contact only with one frame, three only with four frames, four with both and 85 with neither.](skills/ye-skill/references/style-examples/pairs.svg)

[✎ Editable SVG](skills/ye-skill/references/style-examples/pairs.svg) &nbsp;·&nbsp; [Paired counts CSV](skills/ye-skill/references/style-examples/pairs.csv)

**Eleven pairs changed outcome.** Eight favored the four-frame policy and three favored the one-frame policy. Reporting only the net difference would hide the three new collisions.

### 04 &nbsp; Where did the rates differ?

![Collision counts fall from 10 to 5 under 12 metres and stay at 2 for larger gaps.](skills/ye-skill/references/style-examples/comparison.svg)

[✎ Editable SVG](skills/ye-skill/references/style-examples/comparison.svg) &nbsp;·&nbsp; [Table layout](skills/ye-skill/references/figures-tables.md) · [19 visual patterns](skills/ye-skill/references/visual-style.md)

At gaps of at least 12 m, both policies recorded two collisions. Only one of those scenarios was common to both policies. The grouping alone cannot establish a 12 m threshold.

<a name="edit"></a>

## ✍️ From a broad claim to a defensible result

**Original draft**

> Our four-frame model significantly improves driving safety by detecting cut-ins earlier.

**Revised Results**

> Across 100 paired cut-ins, the four-frame policy recorded 7 collisions and the one-frame policy recorded 12. The difference was confined to the 50 scenarios with initial gaps below 12 m, where the respective counts were 5 and 10. At larger gaps, both policies recorded 2 collisions. Three collisions occurred only with the four-frame policy.

| Phrase in the draft | What a reviewer would need |
|---|---|
| *significantly* | An uncertainty estimate or a suitable paired analysis |
| *driving safety* | Evidence beyond contact with one scripted vehicle over two seconds |
| *detecting cut-ins earlier* | Time-aligned detection evidence across cases |

### 💬 A reviewer asks

> Did the four-frame policy avoid every collision observed with the single-frame policy?

**Reply**

> No. Both policies collided in 4 of the 12 scenarios in which the single-frame policy collided. In 3 other scenarios, only the four-frame policy collided. The lower total therefore includes changes in both directions.

[Results guide](skills/ye-skill/references/results.md) · [Reviewer replies](skills/ye-skill/references/response.md)

<a name="toolbox"></a>

## 🧰 Writing guides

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

<details>
<summary><strong>🔍 Check a closed-loop claim</strong></summary>

```text
$ye-skill
Trace one step from observation to action and back to the next observation.
Which actors respond to the ego? Which trajectories are fixed?
Flag every claim about perception that relies on braking alone.
```

</details>

<a name="install"></a>

## 📦 Install

**With Codex** &nbsp; Paste this request in a chat with the skill installer available.

```text
Install the Codex skill from https://github.com/BoyaoPeng0309/Ye-skill at skills/ye-skill using $skill-installer.
```

**Manually** &nbsp; [Download ye-skill.zip](https://github.com/BoyaoPeng0309/Ye-skill/releases/latest/download/ye-skill.zip) and extract the inner `ye-skill` directory into your personal skills folder. The default layout is `~/.agents/skills/ye-skill/SKILL.md`. On Windows the same folder is under `%USERPROFILE%\.agents\skills`. If you already have a customized copy, keep a backup before replacing it. Open a new session and invoke `$ye-skill`.

The [skill folder](skills/ye-skill) is self-contained. Writing requires no additional packages. The [Matplotlib styles and LaTeX macros](skills/ye-skill/assets) are optional. The skill works from supplied evidence. It does not run experiments or certify results. See the [editorial checks](tests/README.md) for sample acceptance criteria.

## 🤝 Credits and license

Adapted from [Mobility Manuscripts](https://github.com/alnyuan2512137-afk/Mobility-Manuscripts) under the [MIT License](LICENSE). This edition adds bilingual editorial guidance, reviewer replies, case analysis, plotting styles and original editable examples. All demonstration data are fictional.
