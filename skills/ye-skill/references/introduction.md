# Introduction

## Find the question the paper can answer

For a rewrite, identify the practical decision, what the literature already makes possible, and what the reader still cannot decide. State the unresolved issue as a question that makes sense before the proposed method has a name. Read it alongside the main finding. The question sets the scope of the answer the reader will expect.

The following moves describe a line of reasoning. Several may share a paragraph. Keep an approved paragraph structure when the request is about wording.

1. **Background.** Start with a concrete engineering task and the choice that matters. Explain why different conditions or systems change the choice. A familiar application can establish relevance when the source supports it. Skip a generic opening about the importance of the field.
2. **Gap.** Acknowledge what existing work can do. Explain what remains uncertain about the task and the consequence for design or evaluation. Keep only the literature needed to reach that uncertainty. Leave the fuller comparison to Related Work.
3. **Question.** State the central unknown once. Prefer a declarative research aim. Reserve a direct question for a genuine research question when that form is requested or established. Avoid rhetorical hooks. Reuse a previously defined setting name. Leave secondary variables and implementation choices to the approach unless they are themselves the research question.
4. **Challenges.** Derive each difficulty from a requirement for answering the question. Explain why a simple approach falls short and what capability is needed. Name the challenge consistently. Introduce technical modules later.
5. **Proposed framework.** Explain what the paper does about each difficulty in the same order. Introduce a method's full name and abbreviation where its role first becomes clear. Keep architecture details, equations, and parameter choices for Methods.
6. **Contributions.** State the new capability, the mechanism that enables it, or the knowledge obtained. End with what was learned and how that helps a reader make a choice.

## Establish why this setting deserves a separate study

Use a reader’s transfer question. If the closest paper had already answered its own question, what would still be unknown here? Identify a task-specific constraint, explain which conclusion may change and connect it to the new comparison. A change of location or dataset alone rarely answers that question. Claim uniqueness only with supporting evidence.

For instance, if earlier work measured one decision and the current task involves repeated decisions, explain what can change between decisions and why a single observation cannot show it. A statistic about deployment alone cannot establish that interaction with human drivers limits deployment. Remove that leap unless the manuscript supplies the link. Introduce a theoretical label only when its role is clear.

Explain the gap through the decision that previous evidence leaves open. Describe the proposed contribution in terms of the comparison or capability it adds. Leave hypothetical objections to the new work out of the opening.

## Repair repetition in the opening

Give the opening paragraph the practical question and the next paragraph the unresolved issue. If both paragraphs describe the same inputs, trends, or system categories, define them once. Use the saved space for the consequence of the gap.

**Illustrative opening**

> A transit operator must decide when to hold a departing bus for passengers transferring from a delayed service. Holding the bus protects the connection but delays passengers already on board.
>
> Arrival forecasts indicate when the connecting bus is likely to arrive. The same forecast can support different holding decisions on routes with different service intervals. We examine when the service interval justifies holding a bus for transferring passengers.

A paragraph on forecast accuracy would need to explain why an inaccurate forecast affects that decision. A paragraph listing prediction architectures would interrupt the argument.

## Connect challenges to contributions

Use a private working table for a substantial rewrite. A short illustrative row is shown below.

| What the question requires | Why this is difficult | What the approach does | What the reader learns |
|---|---|---|---|
| Compare the consequences of waiting and departing | Passengers have different onward travel options | Estimate the delay each option imposes on both passenger groups | Identify when waiting reduces total passenger delay |

Keep one clear relationship per row. Combine difficulties with the same explanation. Preserve existing challenge names, align their order with the approach, and avoid claiming a one-to-one correspondence where a method addresses several needs.

Write one sentence per contribution where possible, at most two by default. Use as many distinct contributions as the evidence warrants. Give each one a recognizable keyword that can recur in the abstract or a response letter. A study that primarily reports a finding can lead with that finding. Avoid a list of development steps or a second copy of the framework paragraph.

## Check coverage in both directions

Add the specific gap before each row and the supporting experiment or observation after it. Read down the columns. For example, if the introduction promises both variation **between drivers** and changes in trust **within an interaction**, a time-varying model alone need not answer the first question. Recover the missing comparison from the supplied material or narrow the promise. Never invent an extra gap or experiment for symmetry.

Cut implementation steps, routine calibration and the long section-by-section roadmap before cutting the reason the study matters. Retain a validation setting if it explains how a stated challenge is tested. Treat page targets as manuscript-specific.

## Carry the promise into Results

For a request to rethink the whole story, begin with the supported answer. Follow [the guide to connecting findings](framing.md#decide-what-connects-the-findings). Name the unresolved decision before a contribution and the specific comparison it enables afterward. A broad application label cannot replace that link.

Trace each emphasized contribution to a result paragraph that actually explains it. If the central question distinguishes two possible explanations, give the comparison between them priority over a list of subgroup estimates. Distinguish differences in group composition from differences within comparable conditions. Do not invent a decomposition, a mechanism, or a stronger claim to complete the narrative.

## Check the transition

Read the last sentence before the question and the question together. If the question introduces a new object, define it earlier. If it merely repeats the preceding sentence, let the preceding sentence establish why the answer matters. The first challenge should explain a concrete obstacle to obtaining that answer.
