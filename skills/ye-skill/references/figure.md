# Designing a research figure

Use this guide with [the visual guide and gallery](visual-style.md) to plan, draw, or critique a figure. For a caption, a table or placement in a manuscript, use [Captions, tables and layout](figures-tables.md). For the argument and equations behind a method, use [Writing the Methods section](methods.md).

## Decide what the reader needs to see

**Research question → Figure purpose → Information selection → Visual representation → Evidence and interpretation**

Complete one sentence before choosing a layout: *The reader needs to see ___ to understand ___.* If the gap is a mechanism, show what changes inside it. If the gap is a finding, show the comparison. A concept drawing can explain a design, but it cannot stand in for a measurement.

| Reader's question | Start here | What the figure must make visible |
|---|---|---|
| Why was the study designed this way? | [Research framework](#research-framework) | The unresolved question and the comparison that can answer it. |
| How is an output produced? | [Model architecture](#model-architecture) | Where the information changes and which operation consumes it. |
| Under what conditions does a result change? | [Quantitative results](#quantitative-results) | The contrast, its baseline and the variation hidden by an average. |
| How did a particular outcome arise? | [Qualitative analysis](#qualitative-analysis) | An event, a response and a consequence on the same timeline. |

These are alternatives, not a required set. If a table already gives the exact values, a second display earns its place by revealing a pattern the table obscures. If the author wants a plan, provide the purpose, panel order, visual encodings, key arrows or comparisons and any missing inputs. Do not draw or insert it yet.

## Research framework

For an introductory figure, prefer a picture of the unresolved problem over a generic work plan. Pick one or two cases that make the obstacle visible. Where possible, repeat the same base scene and add one important change per panel. Clearly mark an exceptional example. Avoid forcing the reader to decode multiple nested cases, signals and actions at once.

When a workflow is useful, give each module a visible input, output and link to the gap it addresses. Name decisions in ordinary words beside the decision point. Reserve mathematical notation for quantities that the reader needs to follow. Show the problem before the solution without implying a result.

- **Research question.** Put the decision or contrast in view. Show the same situation under two alternatives, the information available to each system, or the competing consequences of a choice. A question alone rarely needs a full panel. Leave the winner open.
- **Challenges.** Depict what makes the decision difficult. A changing forecast, for example, can be shown against a deadline that stays fixed. Match each difficulty to the part of the study that addresses it. Do not introduce module names in place of problems.
- **Proposed framework.** Follow the material from the starting conditions through the proposed operations to the observation used for evaluation. If two systems run separately, split the paths and bring them together at comparison, not at a shared action. Let a baseline bypass a module it does not use.

For a wide figure, try two upper panels for the decision and the obstacle, then one lower band for the comparison. Reuse an object across panels when its role persists. Use a real example, a schematic and a process view for different jobs instead of drawing the same flow three times.

A **method overview** can instead show how a candidate becomes a decision and then an executed action. Show the baseline, optional paths and feedback destinations. Leave internal representations for the local model diagram. If the same graphic already explains both research design and execution, omit the duplicate.

## Model architecture

Trace one input all the way to the quantity used downstream. Put the most consequential transformation where a reader can inspect it. The number of layers in the implementation is a poor guide to the space each operation deserves.

| Part | Drawing decision |
|---|---|
| Inputs | Use distinct visual forms for different information, such as a trajectory, a map or a sequence. Keep parallel streams separate until they actually meet. |
| Encoding and fusion | Show what each stream becomes. Label the operation where the streams first interact. Do not draw a direct connection that bypasses an encoder. |
| Key mechanism | Expand one operation locally. For attention, show which items exchange information. For selection, show the candidate set and what survives. A colored box alone does not explain the distinction. |
| Output | Label the predicted quantity. Show the conversion to a usable action, if any. A predicted arrival time is not a departure decision. |
| Training | Separate targets and loss paths from inference. Mark frozen or bypassed components only when supported. A forward connection alone says nothing about parameter updates. |

For a narrow column, keep a vertical path with a small inset beside the key operation. For a wide model diagram, order the main stages left to right and place supervision off that path. Use a small number of named boxes for operations that have no clearer visual representation.

**Check every return arrow.** What was executed? What changed? What stays fixed? Which operation runs next? Trace one ordinary update and one stopping condition. In a bus transfer example, a new arrival estimate can trigger another wait for the *same* bus. Returning the arrow to bus selection would describe a different controller. Keep repeated sampling, training feedback and real execution distinct.

## Quantitative results

Write the comparison before choosing a chart. Identify the unit of observation, which observations are actually paired, the groups or conditions, the reference and the units. Use the supplied definition of each quantity. If these are unclear, ask for the missing distinction rather than silently creating a sample or statistic.

| Purpose | Useful starting point | Check before drawing |
|---|---|---|
| Compare methods or ablations | Aligned dots or grouped bars | Keep the same baseline. Use zero for bar lengths. Keep joint changes joint. |
| Vary a parameter | Points at the tested values, connected when ordered | Do not imply intermediate measurements or a monotonic response. |
| Show a distribution | Box or violin plots | State what each sample represents. For very few cases, show the observations directly. |
| Compare matched outcomes | Paired dots, connecting lines or signed differences | Preserve the matching key. State the subtraction direction and show zero for differences. |
| Compare conditions in a grid | Matrix or heatmap | Define rows, columns, denominators and the scale. Distinguish missing values from zero. |
| Explain a trade-off | Scatter plot with identified alternatives | Retain both objectives and their directions. Do not infer a frontier from unsupported points. |
| Show a response over time | Aligned traces | Use the same origin, time units and event markers. Distinguish a forecast from what occurred. |

Give each panel one comparison. Keep category order, identities and units stable. Use common limits for comparable quantities. Center signed differences on zero when equal visual weight matters. Prefer aligned panels for different units. If two axes are essential, identify which marks use each axis and avoid inferring association from aligned slopes.

Use error bars only for a defined quantity, such as a supplied confidence interval. Show variation across cases separately from uncertainty about an estimate. Mark a best or worst case only if the criterion is explicit. Keep exceptions visible when they change the answer.

## Qualitative analysis

Use [the case and discussion guidance](results.md) to identify what the images add to the statistics. Group scenes by the physical question each answers. A figure grid should follow the grouping, even when groups have unequal sizes. Choose a case for the part of a result that needs explanation. A useful pair may share an outcome but differ in how it arose, or share a decision but have different consequences. A case illustrates a process. It does not establish how often the process occurs.

- **Coverage:** show different functions or situations at a consistent scale. Avoid nearly identical examples.
- **Time:** choose frames before a change, at the decision and after its consequence. Use actual times when timing matters. If spacing is irregular, label it.
- **Comparison:** put systems or cases in rows and matched moments in columns. Keep the reference frame, crop, viewpoint and object identities stable. Align by event rather than clock time when that is the intended comparison, and say so.
- **Failure or mechanism:** show the last state shared by the alternatives and the first point of divergence. Mark the object involved in the outcome, which may differ from the one that initiated the interaction.

Use each view for a separate purpose. A plan view can show relative positions, a sensor view what was visible, and a speed or distance trace when the response changed. Align the frame times with the trace. Label the event actually recorded. Keep speculative alternatives and rebuttals out of callouts. Do not present a schematic as a recorded frame, or infer an unobserved intention from a trajectory.

## Visual design

Inspect a figure the author has approved. Carry over the project's typography, line weights, spacing, arrowheads and color meanings. Match the intended medium: a repository illustration, a paper figure and a talk slide need not share a font or density.

- Sketch at the final width. Use a single column for one path or local detail and two columns when aligned comparisons need the space. Shorten labels or split the view before reducing type.
- Keep the reading direction consistent. Reserve a margin for return paths. Distinguish data flow from supervision or alternatives with line styles, labels or symbols. Avoid arrow crossings and ambiguous endpoints.
- Reuse colors for the same entities. Pair them with shapes or line styles so the comparison survives grayscale. Use whitespace, alignment and light separators before adding another frame. Reserve the strongest contrast for the decision or evidence that matters.
- Use the paper's terms, symbols, capitalization and units. Keep panel letters in reading order, give repeated axes or legends a shared home, and remove titles that repeat the caption.

Read the picture without the surrounding text. Can a reviewer identify the comparison, the baseline, and the marked exception? Enlarge a small signal or provide a relevant viewpoint when interpretation depends on visibility. Combine like panels and use shared legends when that improves comparison. Use a clear reading path for complex displays.

### Reference selection and transfer

Read [the visual guide and gallery](visual-style.md) and use the numbered layout notes and inspect a relevant editable example before committing to a layout. Translate the relationships into the author's own objects and evidence. Keep one dominant comparison at actual publication width. Only use strokes, frames and colors that encode a relationship or separate groups.

- For a first figure use 01 for a mechanism or 07 for a comparison across model families. With limited evidence, expand the unresolved problem rather than filling an empty result column.
- For an architecture use 02 for different access at training and deployment, 03 for a theoretical mechanism, 08 for branches over time and 13–14 for reconstruction and physical change. Pick the closest structure.
- For result plots use 04 for complementary diagnostics, 10 for repeated models, 12 for distributions and 18 for cumulative counts. Distinguish observations, fitted values and uncertainty. Prefer dots for narrow differences that would require truncated bars.
- For camera evidence use 06 for event-aligned traces, 16 for a single-column summary, 11 for different cases and 19 for matched repeated views of one case.

## Figure, text and delivery

The prose states why the reader needs the figure. The figure shows the relationship. The caption identifies how to read it. An equation specifies the exact operation where needed. Check them by following one object or observation across all four. If a diagram and the supplied description disagree, identify the conflicting arrow or label rather than silently choosing a mechanism.

For artwork requests, preserve editable text, paths and arrows in the requested format. Prefer SVG for line work, native objects for an editable presentation, and a vector PDF for a paper when supported. A flattened image on a slide is not an editable diagram. For plots, retain the supplied values and the plotting source. Label fictional examples and keep them separate from research evidence.

Inspect the rendered figure at the target width for label overlap, cropping, arrow routing, symbol rendering and panel alignment. Check the surrounding page only when insertion or compilation was requested. Deliver the requested files and mention unresolved issues. Do not change the manuscript, run experiments or publish figures on the strength of a drawing request alone.
