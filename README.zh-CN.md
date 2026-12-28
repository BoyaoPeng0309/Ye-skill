![Ye-skill · Engineering manuscripts, figures and reviewer replies](assets/readme/cover.svg)

<p align="center">
  <a href="README.md">English</a> &nbsp; / &nbsp; 简体中文
</p>

# Ye-skill

**面向工程科研的中英文论文写作技能。** 可以从笔记起草方法章节，重写结果段，设计论文图表，也可以逐条回复审稿意见。你可以用中文讨论逻辑，直接获得英文成稿。没有指定翻译时，稿件沿用原语言。

[下载技能](https://github.com/BoyaoPeng0309/Ye-skill/releases/latest/download/ye-skill.zip) &nbsp;·&nbsp; [安装](#安装) &nbsp;·&nbsp; [试写一段](#试写一段) &nbsp;·&nbsp; [写作指南](#写作指南) &nbsp;·&nbsp; [English](README.md)

## 试写一段

公交优先让高峰期的公交车少等了 12 秒，横向道路上的车辆却多等了 5 秒。能据此说整个路口的平均延误下降了吗？把下面的虚构案例直接发给 Codex 即可试用。

```text
$ye-skill
请根据下列材料改写英文 Results，并用两句话回复审稿人。
审稿人问，信号优先是否降低了整个路口所有车辆的平均延误？

原稿
Our innovative signal strategy dramatically improves traffic flow.

平均延误（秒）          固定配时    公交优先
公交车，平峰               18          18
公交车，高峰               36          24
横向道路车辆，平峰         11          11
横向道路车辆，高峰         14          19

缺少各组车辆数和不确定性估计。只写描述性比较，直接返回英文成稿。
```

**结果段**

> At peak demand, mean bus delay fell from 36 to 24 s with signal priority. Mean delay on the cross street rose from 14 to 19 s. Off-peak means were unchanged for both groups.

**审稿回复**

> The intersection-wide change remains unknown because the vehicle counts needed to weight the two groups are unavailable. At peak demand, buses saved 12 s on average while cross-street vehicles waited 5 s longer.

两组车辆的平均延误各自有分母。直接把 12 秒减去 5 秒，无法反映路口的实际车流构成。更多示例见[实验与讨论](skills/ye-skill/references/results.md)。

## 从研究设计到实验证据

### 01 &nbsp; 先画清决策发生在哪里

![同一辆公交车在绿灯开始后第 10 秒到达，两种配时方案下的信号状态不同](skills/ye-skill/references/style-examples/design.svg)

示意图中，公交车在绿灯开始后第 10 秒到达。固定配时下绿灯已结束，公交优先方案还有 3 秒绿灯。这个周期用于解释规则，前面的分组均值来自独立构造的示例数据。

[可编辑 SVG](skills/ye-skill/references/style-examples/design.svg) &nbsp;·&nbsp; [科研绘图指南](skills/ye-skill/references/figure.md)

### 02 &nbsp; 同时呈现收益和代价

![高峰时公交车和横向道路车辆的延误变化方向相反，平峰时两组均值不变](skills/ye-skill/references/style-examples/delay.svg)

共用横轴便于比较变化方向和幅度。平峰时两种配时的均值重合。没有提供区间估计，图中只画均值。

[可编辑 SVG](skills/ye-skill/references/style-examples/delay.svg) &nbsp;·&nbsp; [对照表版本](skills/ye-skill/references/style-examples/comparison.svg) &nbsp;·&nbsp; [19 种图表布局](skills/ye-skill/references/visual-style.md)

## 写作指南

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

## 安装

**通过 Codex 安装**　在支持技能安装的会话中发送以下请求。

```text
请用 $skill-installer 安装 https://github.com/BoyaoPeng0309/Ye-skill 仓库中的 skills/ye-skill。
```

**手动安装**　[下载 ye-skill.zip](https://github.com/BoyaoPeng0309/Ye-skill/releases/latest/download/ye-skill.zip)，解压后将其中的 `ye-skill` 文件夹放入个人技能目录。最终路径为 `~/.agents/skills/ye-skill/SKILL.md`。Windows 用户可打开 `%USERPROFILE%\.agents\skills`。若已有自定义版本，替换前请先备份。新开会话后输入 `$ye-skill` 即可调用。

[技能目录](skills/ye-skill)可独立使用，写作无需安装额外依赖。[Matplotlib 样式和 LaTeX 宏](skills/ye-skill/assets)按需使用。技能依据给定材料写作，实验执行和原始数据核验需另行完成。[查看验收示例](tests/README.md)。

## 致谢与许可

基于 [Mobility Manuscripts](https://github.com/alnyuan2512137-afk/Mobility-Manuscripts) 扩展，遵循 [MIT 许可](LICENSE)。本版增加中英文改稿偏好、审稿回复、案例分析、绘图样式和原创可编辑示例。演示数据均为虚构。
