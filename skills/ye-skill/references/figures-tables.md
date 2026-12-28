# Captions, tables and layout

Use this guide once the exhibit has a clear purpose. For selecting, drawing or reviewing a figure, use [Designing a research figure](figure.md).

## Introduce an exhibit in the text

Lead with the finding. Integrate the exhibit into the sentence using wording such as “in Table 2” or “as illustrated in Fig. 3(a).” Avoid making a table or figure the actor and avoid detached parenthetical citations to exhibits. Use full “Figure” at a sentence opening and “Fig.” within a sentence unless the venue specifies otherwise. Keep subfigure letters as part of the reference. Do not confuse this preference with the format for literature citations.

Follow the exhibit's reading order. Pair the upper group with its finding before moving to the next group. For cases, link the same event across the quantitative panel and the camera frames. When revising the layout, check the page of the first substantive mention against the actual float. Prefer that page or the next one within the same section. Avoid two-page jumps, stranded captions and detached legends. Follow venue float rules, preserve approved pages, and inspect the compiled pages before claiming a fix. The caption should make the element understandable independently.

| Avoid repeating | Prefer when supported |
|---|---|
| As shown in Table II, it can be seen that the delay is lower. | Mean delay was lower with adaptive scheduling at peak load, as shown in Table II. |
| Performance improved (Fig. 3). | The gap between the two curves in Fig. 3 widened above half load. |
| Figure 4 shows the overall architecture of the proposed method. | The receiver combines the two estimates before decoding, as illustrated in Fig. 4. |

Use the manuscript's preferred reference form consistently. A compact LaTeX default is `Fig.~\ref{fig:delay}` and `Table~\ref{tab:delay}`. Follow the venue for sentence openings, plural forms, and captions. Use the actual subfigure labels and the project's cross-reference macros. Keep citation links distinct from revision colors.

## Captions

Identify the subject and comparison first. Give the meaning of panels, the controlling condition, and any unusual encoding needed to read the result. For a difference, state the subtraction direction and baseline. For box plots or uncertainty bars, use the supplied definitions. Define which series belongs to which axis when two scales are used. A self-contained caption names the measured event, reference and relevant sample. Keep the definitions needed to interpret the display. Omit hypothetical objections, untested mechanisms and generic cautions.

Name the groups directly in the legend or caption, including the control. Use classification names that match the measured outcome. If one category contains another, either show the nesting or label disjoint regions explicitly. Put a key proportion and its denominator next to the relevant region when legible. For a change, name what is subtracted from what on the axis or in the caption. Say what varies across panels and where to start reading.

**Illustrative caption**

> Delivery delay under fixed and adaptive scheduling. Panels (a) and (b) show light and peak loads, respectively. Each curve gives the mean across receivers.

A caption must make sense on its own. Give the comparison and the unit once. If the bars already carry their values, a short caption can be enough. For example, “Share of arriving ships that waited over two hours for a berth at each port.” Explain any unfamiliar encoding. Skip a list of every bar unless requested.

## Tables for exact comparisons

Use the title or a spanning header to supply the shared context. A short header can then state the event and unit. Under “Waiting times for ships arriving at each port”, use “Port”, “Arrivals” and “Waited over 2 h (%)”. Put an unusual denominator in a note. Avoid turning a header into a definition. When only a label was requested, return that label.

- Group table columns by meaning. Align numbers and vertically center row labels that span multiple lines. Use one precision per comparable group. For a ranking table with comparable results, use bold for the best value and underline for the next distinct value if the venue allows. For a paired study, lead with the contrast instead. Respect the indicated direction and state the convention once.
- Keep the order of paired values explicit. Distinguish a percentage change from a change in percentage points. Do not format a missing measurement as zero.
- Give exact values enough space. Use a wide table or split related groups into aligned panels before shrinking the whole table. Keep units with their headers and method names with their citations.

Where several exhibits share a format, consider a single figure with labeled panels. A sparse table can become a direct annotation. Keep the table if readers need exact values. Align row names with the actual distinction, such as outcome versus strategy. Check first mention order, unique labels, automatic cross-references, heading levels and numbering after reordering.

## Select a table by the comparison

For table design, consult the numbered patterns and table example in [the visual guide](visual-style.md). Read the first column and the main outcome column together before adding secondary metrics. Preserve the user's native Word or LaTeX workflow. Tables should stay editable.

| Reader’s question | Layout and emphasis |
|---|---|
| Which methods are comparable? | 05. One block per data source or protocol. Place method and citation first, group capability flags tightly, then align outcome columns. Put arrows in headers. Use a thin rule between blocks and a quiet gray row for the focal configuration. Rank inside each compatible block only. |
| Which component matters? | 17. Group switches under a common heading, keep the full model next to the variants, distinguish disabled, unreported and inapplicable settings. Mark simultaneous changes honestly. No global winner styling for a descriptive ablation. |
| What does the intervention change within each model? | 09. Use a light lavender family strip, merge repeated labels, pair control and treatment at the same stage. Tint only the treatment cells or row pale blue. Keep stage-level effects beside their matched baseline and separate any aggregate score. |
| Which result leads on each dataset? | 15. Use a two-level header with short rules under dataset names. Repeat metrics in the same order. Optional muted green cells reinforce bold best and underlined second. Do not add treatment shading on top of rank shading. |

Use booktabs-style rules and whitespace by default. Add a short separator only where it clarifies a group. Use consistent decimal precision within a column and align the decimal points. In LaTeX, use S columns from siunitx for plain numbers, or a separate delta column when formatted suffixes would disrupt alignment. Do not squeeze wide tables with global scaling. Move minor metrics or split by scientific question first.

Compute a ranking only for verified comparable values, respecting the score direction. Display ties consistently. If precision hides a difference, show adequate precision or state the tie at the displayed precision. A shaded row identifies a configuration, not superiority. For differences, name the reference, subtraction order, units and whether values are percentage points or relative percentages. Avoid red/green as the sole cue. Do not silently treat a missing result as a loss.

### LaTeX support

Use [the optional table macros](../assets/ye-tables.tex) with booktabs and xcolor with table support. For an existing document, reuse its packages and adapt locally. Copy only the needed macros into the authorized source or include a local copy with the deliverable. Do not leave absolute links to the skill. Use \YeGroup{column count}{group label} before a group, \YeFullRow or \YeTreatmentRow at the start of a row, \YeChange{signed change} after the value, and \YeBest{value} or \YeNext{value} for unshaded ranks. For 15 only, \YeTopCell{value} and \YeSecondCell{value} add cell shading. Check rule spacing and merged cells in the built PDF.

## When a layout change is requested

- Place the exhibit near the passage that uses it. Check the target column width and the order in which the reader encounters floats. Leave artwork and layout untouched during a prose-only edit.
- Distinguish whitespace inside an image from caption spacing, float placement, or column balancing. Fix the responsible layer locally. Check neighboring pages before changing document-wide spacing. Avoid forcing content into position with large negative skips.
- Preserve float order and labels. When compilation is requested, inspect the affected pages for clipping, missing symbols, excessive gaps, and text too small to read.
