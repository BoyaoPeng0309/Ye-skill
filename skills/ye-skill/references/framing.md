# Title, abstract, and conclusion

## Keep the claim aligned across sections

Before drafting, express the question, the main answer, and its practical consequence in one sentence each. Use the same object and conditions in all three. This is an editing aid. Show the three sentences only when the author asks to discuss the logic.

| Location | Job |
|---|---|
| Title | Identify the object and central relationship, task, or technical advance. |
| Abstract | Give a self-contained reason for the study, the approach, the principal finding, and why it matters. |
| Introduction | Explain why the answer was needed and how the paper obtains it. |
| Contributions | Identify the advances and the knowledge gained. |
| Discussion | Explain the observed pattern and distinguish its interpretation from the observation. |
| Conclusion | Answer the original question and state what the answer enables. |

If the author asks to synchronize only the abstract and conclusion, use the accepted body as context. Leave the introduction, figures, and claims in the body untouched.

Use the actual population or test condition in the finding. Let the final sentence carry the answer or its practical consequence. Omit routine warnings about transfer, generic future work and a second list of caveats. Preserve material uncertainty in a standalone abstract even if the same estimate appears in Results.

## Choose what earns space

Identify the finding that changes the reader's decision and any condition that changes the answer. Privately match each claim in the title, highlights and abstract to a specific Results passage and exhibit. If the main comparison exists only in a table, give it a substantive explanation in Results when authorized. Otherwise narrow the claim. Flag the mismatch in a requested critique. Leave routine checks, intermediate metrics and backup comparisons in their proper section or supplement. Keep adverse outcomes and uncertainty that affect interpretation.

## Title

Decide whether the central contribution is a finding, a comparison, a method, or an application. Put that emphasis early. Retain a method in the title when developing it is itself a contribution. Avoid unnecessary acronyms, promotional adjectives, and generic prefixes. Aim for a compact title that fits the target layout, often within two lines. Never remove a material condition or alter an approved title for line breaking alone.

For alternative titles, vary the focus. Briefly explain the choice each makes. Two illustrative alternatives are “When Bus Holding Reduces Passenger Delay” and “Estimating the Cost of Missed Connections for Bus Holding Decisions.” The first emphasizes a finding and the second emphasizes a technical task.

## Abstract

### Decide what connects the findings

Read the approved opening and the relevant comparisons before drafting. For a story or planning request, give a one-sentence thesis and a specific reason for keeping, merging, moving or dropping each disputed point. If the author wants prose, make these choices silently. Keep the approved part verbatim when the task names only the remainder.

1. Set the numbers aside for a moment. What practical choice or scientific uncertainty prompted the study? Write the answer in ordinary words. Use the study's **finding** as the subject of each point. A method name, a list of conditions or a policy slogan cannot carry that point.
2. Give each finding a distinct job. For each one, name the comparison, what changed and how that changes the answer. If the middle point feels detached, identify what the reader can now distinguish that the first finding left open. Use that distinction to connect the evidence. If there is no such link, propose moving the detail or replacing it with a better supported finding. Avoid inventing a sequence, institutional practice, assignment of blame or recommendation just to connect the points.
3. Hide the heading, numbers and labels. Read only the sentences that express the findings. They should still answer the opening question together. If they could be reordered freely, check whether they answer parallel parts of one question. Preserve genuinely parallel findings. For a whole-paper plan, map each answer to its supporting result, contribution, highlight and conclusion. Reuse the meaning with a different job in each section.

### Draft for a first reading

- Begin with the specific difficulty. Replace a generic prevalence claim or an abstract passive opening with a concrete observation and its consequence for the comparison. Keep an approved opening when it is outside the edit. Avoid asserting what regulators, operators or researchers routinely do unless documented.
- Keep the data source, unit of analysis and the comparison that makes the answer possible. Report an indispensable method by saying what it estimates. If two operations need different subjects or objects, write two sentences. Avoid a list of tools followed by a list of outputs that asks the reader to match them. Preserve required terms.
- Draft each finding in words first. Then restore the smallest informative numerical contrast. Prefer a single decisive comparison in a short abstract if it suffices. Counts describing the sample serve a different purpose. Cut subgroup inventories, extra estimates and repeated methodological detail first. Retain adverse results, material uncertainty and necessary denominators. Never put results or sample details in parentheses. User-requested finding numbers and standard acronym definitions have separate functions.
- When the author asks for three numbered findings, use (1), (2) and (3) directly before their claims. Skip an announcement that three findings follow. Additional space is for clarity. Treat “about” as a target and “up to” as a ceiling. Preserve a short, complete sentence rather than adding detail to reach it.

### Example with fictional data

A team must decide which cut-ins to replay after a software update. It has results for 100 matched cut-ins, the initial gap for each run and separate speed traces for one pair. If the middle point simply lists speeds, the reader still has no basis for choosing a replay.

> We compared two camera inputs to identify cut-ins that warrant further testing. We replayed the same 100 scenarios with each policy. One policy used the latest image and the other used the latest four.
>
> (1) Collisions fell from 12 to 7 with four frames. (2) The decrease occurred entirely in cut-ins with initial gaps below 12 m. (3) Three scenarios ended in a collision only with four frames. These cases warrant separate review alongside the short-gap tests.

The second point locates the difference and helps select tests. The third identifies cases that a comparison of totals would miss. Keep the speed traces for the case analysis. The numbers and sequence in this example belong to this task only.

### Check the final text

Check the actual last draft after every shortening or restoration. Reconcile the latest word limit, numbering, protected phrases and required findings. When the author gives an upper bound for the complete abstract, count the unchanged opening too. Respect venue rules when supplied.

For a plain English abstract with a word limit or requested numbering, run [the local checker](../scripts/check_abstract.py) when execution is available. Pass only the final abstract as UTF-8 text on standard input or by file. Use only flags that apply. For example, from the skill directory run `python -B scripts/check_abstract.py draft.txt --max-words 180 --numbered 3`. No file is edited. For approximate targets check the count without imposing a hard cap. For LaTeX, count the rendered prose using the requested convention. If tools are unavailable, check manually and avoid unverified exact counts.

The first count includes standalone markers. Use a space after each label and start a numbered finding at a sentence or paragraph boundary. The second omits recognized finding labels. With an unspecified hard limit use the inclusive whitespace count. A status of 1 flags a cap or numbering mismatch. Fix and recount. Review cues are approximate. Inspect each flagged sentence and reread the unflagged ones for sense. A first-use cue asks whether the reader can identify the actual quantity. A density cue asks whether the sentence contains several operations or extra results. Keep a clear short sentence even when it triggers a cue. Keep valid names, technical expressions and essential estimates. Do not include a checklist or count in prose-only output.

### Put the main number in context

Lead with the result that answers the question. For a population comparison, give the overall result first. If the groups have unknown totals, the composition of successful cases cannot establish which group has a higher success rate. Omit a secondary breakdown that distracts from the main question. Introduce a nested breakdown with “Of those …” or “Among these …” and explicitly name the subset. Prefer a short contrast over a string of decimals. Round narrative estimates only when interpretation survives, mark approximations, and retain exact counts and source values where needed. Preserve precision for thresholds, close differences, uncertainty and small rates. Never round away a nonzero risk or force rounded percentages to add to 100.

**Illustrative edit from fictional counts.** Of 400 trials, 119 improved. Of those 119, 59 benefited both groups, 42 benefited only the first and 18 only the second. If the question concerns joint benefit, a useful abstract sentence is “Total payoff increased in about 30% of the 400 trials. Both groups benefited in 59 of the 119 trials with an increase.” If the requested quantity is the joint share of **all** trials, report 59 of 400. Keep the two denominators distinct.

For an abstract without results, give the supported question and approach. Flag the missing result outside the draft when needed. Do not fill the result slot with a design assumption, a proposed estimator, or a promise of success.

## Highlights

Give each highlight a different takeaway. Lead with the comparison or condition, make each line intelligible on its own and follow supplied character limits. Keep a method highlight only when it names a substantive capability. Do not repeat a method assumption as empirical evidence.

## Conclusion

Open with the answer to the research question in the terms used in the introduction. Retain a short reminder of the enabling method when it clarifies what was achieved. Include a condition when the evidence shows that it changes the answer. Close by returning to the problem in the opening paragraph. Explain what a reader can now decide or understand, and keep the implication within the scope of the finding.

**Illustrative closing**

> Holding a bus reduced total passenger delay when the next service was infrequent. On routes with short service intervals, the delay imposed on passengers already on board outweighed the benefit of preserving the connection. The service interval can therefore guide when a transfer should be protected.

This fictional passage states the finding, boundary, and decision. It avoids a second methods summary. Mention future work or a limitation when it changes the reader's use of the answer or the author requests it. Keep new results and speculative recommendations out of the closing paragraph.
