![Ye-skill · Engineering manuscripts, figures and reviewer replies](assets/readme/cover.svg)

<p align="center">
  <a href="README.md">English</a> &nbsp; / &nbsp; 简体中文
</p>

**Ye-skill** 是一款面向工程研究者的中英文论文写作技能。可以从笔记起草方法章节，依据数据改写结果段，设计科研图表，逐条回复审稿意见。支持用中文讨论逻辑，直接交付英文成稿。

<p align="center"><a href="#case">🚗 案例</a> &nbsp; · &nbsp; <a href="#try">⚡ 试写</a> &nbsp; · &nbsp; <a href="#gallery">🎨 图集</a> &nbsp; · &nbsp; <a href="#edit">✍️ 改稿</a> &nbsp; · &nbsp; <a href="#toolbox">🧰 指南</a> &nbsp; · &nbsp; <a href="#install">📦 安装</a></p>

<a name="case"></a>

## 🚗 邻车切入时，多看三帧有用吗？

两套端到端驾驶策略从同一场景出发。一套只看当前帧，另一套还能看到之前的三帧。**多看三帧后，哪些场景避免了碰撞，哪些场景反而发生了碰撞？**

> 以下场景、计数和轨迹均为写作演示而构造，未运行仿真。

![邻车切入后初始间距为 10.5 米。100 对场景中，单帧与四帧策略分别发生 12 次和 7 次碰撞。](skills/ye-skill/references/style-examples/cut-in.svg)

[✎ 可编辑 SVG](skills/ye-skill/references/style-examples/cut-in.svg) &nbsp;·&nbsp; [案例说明和数据](skills/ye-skill/references/style-examples/case.md) · [下载 Ye-skill](https://github.com/BoyaoPeng0309/Ye-skill/releases/latest/download/ye-skill.zip)

<a name="try"></a>

## ⚡ 从实验笔记写出方法和结果

安装后，将下面的指令粘贴到新会话即可试写，无需提供稿件。

```text
$ye-skill
根据下列虚构笔记，各写一段英文 Methods 和 Results。
结果段先写总体差异，再写分组比较。仅返回英文正文。

100 对邻车切入场景，每对共享初始场景和此前的相机观测。
在邻车完成换道时接管自车，前车沿脚本轨迹行驶。
两套策略分别接收当前前视 RGB 图像和最近四帧前视 RGB 图像。
每秒决策 10 次，每次输出转向、油门和制动，执行 0.1 秒。
根据更新后的自车位姿渲染下一帧。
自车首次接触前车或满 2 秒时结束，恰在 2 秒接触也计入碰撞。

初始间距      均碰撞    仅单帧碰撞    仅四帧碰撞    均未碰撞
小于 12 米       3          7            2           38
至少 12 米       1          1            1           47
```

**Methods · 一次控制更新**

> We evaluated two end-to-end policies in 100 paired cut-in scenarios. Each pair shared the same initial scene and camera history. Ego control began when the lead vehicle completed its lane change. The lead vehicle followed a scripted trajectory. At 10 Hz, each policy mapped either the latest front RGB image or the four most recent images to steering, throttle and brake commands. The simulator applied each command for 0.1 s and rendered the next image from the updated ego pose. Each run ended at first contact or after 2 s. Contacts at 2 s were included.

<a name="gallery"></a>

## 🎨 四张图，回答四个不同的问题

### 01 &nbsp; 闭环究竟闭在哪里？

![相机图像输入策略，动作更新车辆位姿，改变下一帧渲染结果。](skills/ye-skill/references/style-examples/design.svg)

[✎ 可编辑 SVG](skills/ye-skill/references/style-examples/design.svg) &nbsp;·&nbsp; [方法写作指南](skills/ye-skill/references/methods.md)

自车每执行一次动作，模拟器就根据新的位姿渲染下一帧。两次运行中，前车沿同一条预设轨迹行驶。

### 02 &nbsp; 两秒内，两车的间距怎样变化？

![同步俯视图及速度、间距曲线。单帧策略发生接触，四帧策略仍有 4.8 米间距。](skills/ye-skill/references/style-examples/rollout.svg)

[✎ 可编辑 SVG](skills/ye-skill/references/style-examples/rollout.svg) &nbsp;·&nbsp; [轨迹 CSV](skills/ye-skill/references/style-examples/trace.csv) · [科研绘图指南](skills/ye-skill/references/figure.md)

前车保持 8 m/s，自车初速均为 14 m/s。这个案例中，四帧组比单帧组早 0.8 秒开始减速。切入后第 2 秒，四帧组仍有 4.8 米间距，单帧组与前车发生接触。

<details>
<summary><strong>🧮 复算最后的 4.8 米</strong></summary>

初始接近速度为 6 m/s。前 0.2 秒间距缩短 1.2 米，接下来的 1.5 秒内接近速度线性降至零，间距又缩短了 4.5 米。剩余间距为 10.5 − 1.2 − 4.5 = 4.8 米。

</details>

### 03 &nbsp; 哪些场景的碰撞结果发生了变化？

![8 对仅单帧碰撞，3 对仅四帧碰撞，4 对均碰撞，85 对均未碰撞。](skills/ye-skill/references/style-examples/pairs.svg)

[✎ 可编辑 SVG](skills/ye-skill/references/style-examples/pairs.svg) &nbsp;·&nbsp; [配对计数 CSV](skills/ye-skill/references/style-examples/pairs.csv)

**有 11 对场景的结果不同。** 其中 8 对仅单帧组发生碰撞，另 3 对仅四帧组发生碰撞。

### 04 &nbsp; 差异集中在哪组场景？

![间距不足 12 米组的碰撞数从 10 降至 5，另一组均为 2。](skills/ye-skill/references/style-examples/comparison.svg)

[✎ 可编辑 SVG](skills/ye-skill/references/style-examples/comparison.svg) &nbsp;·&nbsp; [图表排版](skills/ye-skill/references/figures-tables.md) · [19 种图表布局](skills/ye-skill/references/visual-style.md)

初始间距至少为 12 米时，两套策略各发生 2 次碰撞，其中 1 次发生在同一场景中。

<a name="edit"></a>

## ✍️ 从笼统评价到具体发现

**修改前**

> Our four-frame model significantly improves driving safety by detecting cut-ins earlier.

**修改后 · Results**

> Across 100 paired cut-ins, collisions fell from 12 with one frame to 7 with four frames. In the 50 scenarios with initial gaps below 12 m, the counts fell from 10 to 5. Each policy recorded 2 collisions in the other 50 scenarios. Three collisions occurred only with four frames.

| 这句话要交代什么 | 可直接使用的证据 |
|---|---|
| 观察到的变化 | 每 100 个场景中，发生碰撞的场景从 12 个减至 7 个 |
| 差异集中在哪里 | 初始间距小于 12 米的 50 个场景中，碰撞数从 10 降至 5 |
| 哪些结果值得单独报告 | 有 3 个场景仅四帧组发生碰撞 |

### 💬 审稿人追问

> Did the four-frame policy avoid every collision observed with the single-frame policy?

**回复示例**

> No. Of the 12 scenarios with a single-frame collision, 4 also ended in a collision with four frames. The four-frame policy collided in 3 additional scenarios.

[结果分析](skills/ye-skill/references/results.md) · [审稿回复](skills/ye-skill/references/response.md)

<a name="toolbox"></a>

## 🧰 写作指南

### 让每个新词在第一次出现时就能读懂

假设你要比较两条长短不同的道路。写方法时，把怎么算说清楚。写结果时，把两条路的差异说清楚。读者单独看表格也应该知道数字代表什么。

| 位置 | 可以直接写进稿件的表达 |
|---|---|
| 方法 | We divided the number of repairs by the length of each route in kilometres. |
| 结果 | The longer route required more repairs in total. Both routes needed two repairs per kilometre. |
| 表头 | Repairs per kilometre |

[全文用词示例](skills/ye-skill/references/language.md#first-use-throughout-the-paper) · [怎样把几项发现串成一篇摘要](skills/ye-skill/references/framing.md#decide-what-connects-the-findings)

<details>
<summary><strong>试试逐轮改稿与英文摘要检查</strong></summary>

```text
$ye-skill
沿用已确认的开头和三项编号。用一句话说明每项发现回答了什么问题。
第二项与主线脱节时，说明应该换掉哪条证据。先给方案，不改文件。
```

写定稿时可以指定字数上限。用 Python 3 运行[本地检查程序](skills/ye-skill/scripts/check_abstract.py)可以复核纯文本英文摘要的词数、编号和需要回读的句子。[使用说明](skills/ye-skill/references/framing.md#check-the-final-text)

</details>

| 手头的材料 | 可以交给 Ye-skill 的任务 |
|---|---|
| [标题、摘要与结论](skills/ye-skill/references/framing.md) | 选出最能回答问题的一项发现，核对标题和结论是否超出了证据范围。 |
| [引言](skills/ye-skill/references/introduction.md)和[相关工作](skills/ye-skill/references/related-work.md) | 逐项检查研究空白、方法和实验证据的对应关系，保留引用归属。 |
| [方法和公式](skills/ye-skill/references/methods.md) | 沿一次完整计算说明输入、更新和输出，区分固定量与重新决策的量。 |
| [语言](skills/ye-skill/references/language.md)和[修改流程](skills/ye-skill/references/revision.md) | 重写指定段落，沿用人工确认的表述，保留公式、数值和引用键。 |
| [图注与表格](skills/ye-skill/references/figures-tables.md) | 核对单位、分母、子图顺序与正文。 |
| [审稿回复](skills/ye-skill/references/response.md) | 先回答审稿人的实质问题，再列出已核实的修改。 |
| [技术讲解](skills/ye-skill/references/explanations.md) | 将公式转换成适合两分钟组会汇报的中文说明。 |

<details>
<summary><strong>可以直接套用的三条指令</strong></summary>

```text
$ye-skill 对照引言和结论，找出证据不足的地方。先讨论逻辑，不修改文件。
```

```text
$ye-skill 深度改写英文 Results，保留已确认的第一段。逐一核对正负号、单位、置信区间和引用。
```

```text
$ye-skill 用我提供的案例和总体数据设计双栏图。先说明共同参照及每幅子图新增的信息，暂不出图。
```

</details>

<details>
<summary><strong>🔍 检查闭环实验的表述</strong></summary>

```text
$ye-skill
从观测到动作，再到下一帧，追踪一次完整更新。
哪些交通参与者会响应自车，哪些轨迹固定？
用两句话写出减速时刻和最终车距，作为图注。
```

</details>

<a name="install"></a>

## 📦 安装

**通过 Codex 安装**　在支持技能安装的会话中发送以下请求。

```text
请用 $skill-installer 安装 https://github.com/BoyaoPeng0309/Ye-skill 仓库中的 skills/ye-skill。
```

**手动安装**　[下载 ye-skill.zip](https://github.com/BoyaoPeng0309/Ye-skill/releases/latest/download/ye-skill.zip)，解压后将其中的 `ye-skill` 文件夹放入个人技能目录。最终路径为 `~/.agents/skills/ye-skill/SKILL.md`。Windows 用户可打开 `%USERPROFILE%\.agents\skills`。若已有自定义版本，替换前请先备份。新开会话后输入 `$ye-skill` 即可调用。

[技能目录](skills/ye-skill)可独立使用，写作无需安装额外依赖。[Matplotlib 样式和 LaTeX 宏](skills/ye-skill/assets)按需使用。技能依据给定材料写作，实验执行和原始数据核验需另行完成。[查看验收示例](tests/README.md)。

## 🤝 致谢与许可

基于 [Mobility Manuscripts](https://github.com/alnyuan2512137-afk/Mobility-Manuscripts) 扩展，遵循 [MIT 许可](LICENSE)。本版增加中英文改稿偏好、审稿回复、案例分析、绘图样式和原创可编辑示例。演示数据均为虚构。
