# Experiments and discussion

Write from the material supplied by the author. Keep this task focused on the argument and its presentation.

## Select the findings before drafting

Start from the central question and the claims emphasized in the introduction and abstract. For each, identify the decisive comparison, the clearest supporting result and any exception that changes the answer. Explain the main finding early in the relevant subsection. Preserve the method's stage order and previously defined baselines. Read the figure in the same order as the prose. If a headline claim has no evidence, narrow it. Do not manufacture a mechanism or choose only favorable results.

Give each paragraph one new job. Begin with a specific condition, empirical contrast or observed event. Remove opening or closing lines that could apply to any study. The table holds complete estimates. Prose should identify which difference matters, how it varies and what the supplied evidence explains. Retain effects, uncertainty, denominator information and null results needed for a fair reading. Keep routine audit details and secondary figures outside the main narrative when they add no interpretive value.

## Separate the setup from the findings

A short opening can tell the reader what is evaluated and in what order. For each reported experiment, identify the part of the research question it helps answer. Distinguish a comparison that supports a design choice from one that answers the main question. Use this distinction to decide how much space each finding deserves.

- **Data and implementation.** Give the source, unit of the split, sample construction, and major evaluation settings in a natural order. Distinguish records, cases, runs, and participants when the draft does. Describe shared conditions once, then describe comparable settings in the same order. For example, give the inputs, systems tested, and conditions for each setting.
- **Metrics.** Group measures by the quantity or system they describe. Name the property being evaluated before explaining how it is measured. Keep necessary units, thresholds, and references. Reserve formulas for definitions readers need to interpret the findings. A standard measure can often be introduced in a single sentence.
- **Comparison conditions.** Place a condition that changes the interpretation near the relevant comparison. Keep the accounting of samples and versions out of repeated result paragraphs. Avoid introducing results in the setup.

## Build each paragraph around a finding

Write the answer to a local question first. Choose one or two contrasts that make the answer visible, then explain what the contrast suggests. A paragraph supporting a later argument can stop there. Reserve the broader implication for the passage that actually supports it.

**Illustrative source facts**
For a fictional scheduling example, average delay was 24 ms under fixed scheduling and 16 ms under adaptive scheduling during peak load. At light load, both averaged 7 ms.

**Possible result paragraph**

> At peak load, mean delay fell from 24 ms with fixed scheduling to 16 ms with adaptive scheduling. Both schedulers averaged 7 ms under light load.

If the question is “When does adaptive scheduling reduce delay?”, the first sentence gives the answer. If the question concerns test design, add the supported implication that the peak-load test distinguished the schedulers. Explain a mechanism only when the study tested it or supplied evidence for an interpretation.

## Choose the argument that fits the evidence

| Passage | What to emphasize |
|---|---|
| Main comparison | A pattern shared across systems, then an informative difference or exception. Anchor it in a relevant baseline. |
| Method comparison | The trade-off that matters for the task. Acknowledge a competing method's advantage when it affects the interpretation. |
| Ablation | What changed relative to the full method and which function that change probes. Keep a joint change joint in the explanation. |
| Sensitivity | What is held fixed, what is varied, which differences persist, and which change. Distinguish a trend from a strictly monotonic response. |
| Case study | The sequence of events, the observed response, and its consequence. Connect the case to the broader finding it illustrates. |
| Practical implications | Which choice the finding informs, for which objective, and under what conditions. Identify the capability a test reveals when discussing test selection. |

## Give statistical findings, cases and discussion distinct jobs

1. **Statistical findings** establish the conditional comparison, magnitude and uncertainty. When the question asks which explanation accounts for a difference, answer that comparison first and show how the evidence separates the alternatives. Mention group composition only where it bears on the estimate being discussed.
2. **Cases** add evidence unavailable in the aggregate. Start from an observed condition, follow the sequence in the recording or logs, and identify the physical consequence. Use visibility, timing, distance, road geometry or recorded control inputs when supplied. Refer back to the earlier result briefly without replaying its coefficients. If new counts are needed, state the subset and how it was selected. Distinguish descriptive observations from a new statistical analysis.
3. **Discussion** connects the cases and estimates with previous research. Connect the best-supported explanation to the decision it informs. Include a specific uncertainty when it changes that decision. Recommend a concrete test, design choice or regulatory action only to the degree supported. When Results and Discussion are separate, keep broader interpretations and recommendations here.

Group cases by shared physical sequence or engineering question. An unequal grouping or independent short paragraphs are preferable to forcing unrelated cases into symmetric headings. Use familiar scenario names. Keep a case separate when its only link to another is a convenient figure layout. Reorganize figures to match the evidence if authorized.

**Illustrative case using fictional observations**

> A parked van blocked the view of the crossing in Fig. 3(a). The cyclist emerged from behind the van 1.2 s before impact. Braking began 0.4 s later, leaving 0.8 s before impact.

The final time interval completes the example. Stop there. Use the event documented by the source, such as first visibility in a particular view, deceleration onset or a recorded brake command. Keep a rejected interpretation out of the revised paragraph.

## Make later experiments answer the earlier claim

For each validation claim, recover the earlier finding, population, baseline, metric, denominator and expected contrast. Report what agrees or differs on the shared measure. If selection or a change in protocol alters the interpretation, put that fact beside the comparison. Discuss an unresolved question only when it affects the stated objective.

- Distinguish existence, frequency, magnitude and mechanism. One case can demonstrate possibility. A selected subset cannot establish the prevalence in a different population. If samples are paired, show a case-level comparison alongside the aggregate where supplied.
- For a human study, state the available participant profile, group assignment and relevant viewing conditions. Distinguish a proportion of participants from a proportion of trials. Preserve what participants actually saw or heard. Identify a translation as such.
- Compare against the closest prior result using matching definitions. Name what carries over and what differs, then consider a supported explanation. If conditions vary together, label the explanation as a possibility or leave it unresolved. Do not attribute the difference to one factor by default.
- When examples and pooled estimates differ, explain the selection rule. A counterexample can qualify a broad claim. Preserve the exception when compressing the discussion.

**Fictional comparison**

> Both drivers benefited in 12 of 100 simulated encounters. In the driving simulator, both benefited in 3 of 10 trials selected for prolonged interaction.

If a prior study found the same thing under one condition, attach that comparison directly to the finding. For example, “At low demand, both rules yielded a mean delay of 10 s, consistent with the absence of a difference in the earlier study.” Use the source citation supplied with the manuscript. Do not imply a match in absolute values if only the pattern agrees.

If an earlier study reported only an aggregate payoff gain, distinguish it from a gain for both drivers before comparing rates.

## Integrate numbers and references

When a finding moves into the abstract, retain the comparison that actually answers the question. If adjustment changes the ordering, name the two estimates or the reversal. Describe the contrast as adjusted. Preserve which categories were pooled and the reference used. Put the detailed subgroup results in the Results section. See [the abstract guide](framing.md#draft-for-a-first-reading).

Use one decisive contrast where possible. Avoid repeating every numerator as a percentage with the same “or X%” construction. For small samples, prefer counts with a denominator or an absolute difference over dramatic fold changes. Use a single clear scale. Cite exhibits in the sentence, and keep estimates and intervals out of parentheses. Preserve signs explicitly, particularly when an interval crosses zero. If a journal requires another format, follow it.

**Illustrative result**

> After adjustment, the estimated risk difference was 3.2 percentage points. The 95% confidence interval ranged from −0.6 to 7.0 percentage points and included zero.

An interval spanning zero leaves the direction uncertain. Avoid both a firm increase and a claim of equivalence. Include a numerical interval in prose when it changes the interpretation or reporting requirements call for it. Otherwise let the table carry the detail.

## Report limitations with a consequence

Give a limitation space when the design changes the estimate, the comparison or the reader’s decision. If the study asks for a population rate but the second test sampled only initial successes, state that selection and its consequence. For example, “Retesting was restricted to initial successes, so the repeat rate estimates persistence among those cases.” If the paper already reports that conditional rate and asks only about persistence, the denominator carries the qualification.

Do not soften an observed harm to make a paragraph sound confident. Preserve adverse events and null findings. Distinguish equal observed values from demonstrated equivalence. When a primary question remains unanswered, identify precisely what the evidence leaves open.

## Keep the prose precise

- Put values in the sentence. “Delay decreased from 24 to 16 ms” is easier to follow than two parenthetical records. Leave the full set of values in the table.
- Name the object measured. A system score, an event rate, and exposure over time describe different outcomes. Preserve each measure's direction, denominator, and baseline.
- Keep percentage points distinct from a relative percentage change. Preserve exact values in the underlying record, detailed tables and precision-sensitive comparisons. Use readable approximations in narrative summaries as described in [the abstract guide](framing.md#put-the-main-number-in-context).
- Introduce mechanisms as explanations only to the extent supported by the supplied text. When several inputs vary together, report the comparison between configurations. Name a particular driver only with specific supporting evidence.
- End the section with what the findings establish about the original question. Skip generic assurances of effectiveness. Avoid repeating the same observation in the caption, results, discussion, and conclusion.
