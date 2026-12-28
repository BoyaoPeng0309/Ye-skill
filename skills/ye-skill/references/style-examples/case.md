# Closed-loop cut-ins · 可复算的虚构案例

These illustrative values were constructed for writing practice. No vehicle, trained policy or simulator produced these data. Do not use them as experimental evidence.

本例专供练习论文写作。全部数值均为虚构，未实测模型，也没有运行仿真。配对表和单例轨迹分别构造，不能从一条轨迹推算总体结果。

## Protocol

Use the same scene history, starting pose, speed and lead trajectory for both runs of each pair. Start control when the lead car finishes changing lanes. At 10 Hz, one policy sees the latest front RGB frame and the other sees that frame plus the three preceding frames. Both policies map their input directly to steering, throttle and brake. Each action updates the ego pose before the next render. The lead vehicle follows a fixed script. Count the first ego contact with the lead vehicle at or before 2 s. End a run on contact or at 2 s.

A four-frame input spans 0.3 s at 10 Hz. Its first input includes the shared prehistory. After control begins, each policy receives frames from its own rollout.

## One illustrative pair

[View the sequence](rollout.svg) · [21 samples at 10 Hz](trace.csv)

The lead travels at 8 m/s. The ego starts at 14 m/s, with 10.5 m between bumpers. Both stay in lane. In the one-frame example the ego decelerates at 3 m/s² from 1.0 s to contact at 2.0 s. In the four-frame example it decelerates at 4 m/s² from 0.2 s until 1.7 s, then holds 8 m/s.

For each step, add the lead travel distance to the previous gap and subtract the ego travel distance. Piecewise constant acceleration makes the mean of the two endpoint speeds exact within a step.

```text
gap[i+1] = gap[i] + 0.1 * (8 - (speed[i] + speed[i+1]) / 2)
```

The first car closes 6 m in the first second and 4.5 m in the next. The second closes 1.2 m before braking and another 4.5 m while slowing. Its final clearance is 4.8 m. The scene shows one possible response. Earlier detection and the policy's internal reasoning remain unobserved.

## The full comparison

[Paired outcomes](pairs.svg) · [Counts by starting gap](comparison.svg) · [Source counts](pairs.csv)

Each row has four mutually exclusive outcomes. Add both to one_only for the one-frame count. Add both to four_only for the four-frame count. Divide each count by the number of pairs in that row.

| Initial gap | Both | One only | Four only | Neither | Pairs |
|---|---:|---:|---:|---:|---:|
| Under 12 m | 3 | 7 | 2 | 38 | 50 |
| At least 12 m | 1 | 1 | 1 | 47 | 50 |
| Total | 4 | 8 | 3 | 85 | 100 |

The overall difference is −5 percentage points. In the larger-gap group the rates are equal even though the collision outcome differs in two pairs. The 12 m split is a grouping choice. These counts do not identify a threshold or establish a safety benefit on real roads.

## 写作检查

- **控制边界**。自车闭环，前车按脚本行驶。每对场景共享起始条件，后续图像随各自的车辆状态变化。
- **单例和总体**。本例能比较制动时刻，不能据此推出感知时刻。总体发生碰撞的场景数净少 5 个，结果不同的场景有 11 个。
- **分母和单位**。每种策略各运行 100 次，配对单位是场景。12% 到 7% 相差 5 个百分点。没有提供显著性检验或实车验证。
