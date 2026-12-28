# Revision workflow

## Determine exactly what the user wants now

| Request | Action |
|---|---|
| “这句为什么这样写” | Explain the meaning and role. A question by itself leaves the text unchanged. |
| “先梳理思路” | Outline the argument and transition. Do not edit or build. |
| “给我现在的完整文字” | Quote the current passage. Preserve formulas, paragraph breaks, and citation numbers when available. |
| “先给我几个版本，我选了再改” | Draft alternatives in chat. Wait for the selection before editing files. |
| “只改第二段，改完发我，不用编译” | Apply the change to that paragraph and return its full revised text. Skip the build. |
| “只统一用词” | Preserve the content, paragraph order, reasoning, evidence, and references. Change necessary agreement and transitions only. |
| “恢复黑色” | Remove the specified review formatting and retain the approved wording. |
| “恢复上一版” | Restore the specified earlier text within scope. Keep unrelated later work. |
| “重新编译 PDF，其他不动” | Build the current source using the project workflow. Leave the prose unchanged. |

These are examples of intent. Read the whole instruction. “改完给我看” and “先给我看再改” authorize different actions.

## Carry decisions across turns

Keep track of the last accepted passage, the scope open for edits, the outstanding criticism, word budget, required structure and permission to edit files. A later change to one item leaves the others in force. Treat quoted transcripts as source material. Distinguish the author's explicit decisions from an earlier assistant's proposals.

- “先提方案” asks for the recommended argument, the evidence supporting each point and what would be moved or cut. Address the author's named concern first. Skip an unsolicited full draft and file edits.
- “第二个发现跟主线没关系” calls for reselecting the evidence or explaining what the second finding changes for the reader. Adding the paper's theme as a prefix leaves the problem unresolved.
- “第一句读不懂” calls for a concrete new opening. Read the next sentence with it. A sentence-length report or a vocabulary list cannot substitute for a repair.
- “再直白一些，给你更多字数” allows a definition or a second sentence. Preserve the earlier numbering and leave out secondary material already cut.
- In a staged review, stop after the requested passage or plan. Do not automatically add praise, a menu, a comprehension question, a progress claim or an offer to edit the next section. For authorized file edits, carry them out within scope.

## Preserve the author’s own editing decisions

Treat a confirmed or manually polished passage as the voice reference. Identify the preferred version from explicit instructions, including an earlier revision if the author designates it. Preserve its argument, terminology, paragraph order and characteristic phrasing unless the author explicitly opens those choices for revision. For a general deep edit, fix specific problems there and reconstruct weaker surrounding passages as needed. Do not reintroduce discarded wording from an older draft. If approved text contradicts new evidence, flag that conflict and resolve it within scope.

## Rewrite at the right depth

“帮我润色这段” allows substantial revision of that passage. “只改语法” limits the operation itself. “按修改意见重写全文” allows restructuring across the manuscript while preserving explicit constraints. For chat drafts, return the revised text. For file edits, respect the specified format and baseline.

1. Extract the claim, evidence, units, restrictions, citations and approved terms before rewriting. Identify what the reader should learn from each paragraph. Move supporting details next to the claim they support.
2. Where needed, reconstruct a paragraph around its answer, move a method detail out of an opening, merge duplicates and split a shift in actor or level of evidence. Move material between sections only if both are in scope. For a factual gap, narrow the sentence to the supported finding. Explain a gap separately only when asked or when it blocks a faithful revision.
3. Compare the final meaning against the original. Reattach each citation to its own claim. Recheck labels, heading sequence, abbreviations and figure references after moves. Restore a qualification if the shorter sentence changes what was measured or who benefited.

**Illustrative rewrite with fictional inputs**

**Draft**

> To address the complex problem, an innovative strategy is proposed. The proposed strategy has superior performance. In light traffic both strategies yielded a mean delay of 5 s. In heavy traffic the mean delay was 9 s for the proposed strategy and 12 s for the baseline.

**Revised**

> The strategy reduced mean delay from 12 to 9 s in heavy traffic. In light traffic, mean delay was 5 s under both strategies.

The comparison carries the claim. The second sentence keeps the condition under which the benefit disappears. A grammar-only request would retain the original argument and order.

## Establish the baseline

Start from the latest user-edited files. Identify the relevant main source, included sections, macros, and bibliography if needed. Read only enough context to understand the target. A rendered PDF may predate a source edit. If asked to reproduce a passage from a named version, use that exact version.

For a review pass, keep the designated comparison text available independently of the working copy. Use a known revision, a prior user file, or a snapshot of the authorized passage. Preserve edits made by the user. When the exact baseline is unavailable, state the limitation and request only what is needed for an exact comparison. Do not label a reconstructed comparison as exact.

## Final pass for defensive prose

Read the revised opening, each contrast and the final clause of every paragraph. Remove implied objections and boilerplate attached to a sound result. Check that the edit has not moved the same disclaimer to a footnote, a caption, the conclusion or a closing note. Restore any changed scientific meaning, including a genuine negative result, an exclusion or a meaningful qualifier. In a grammar-only task or an exact quotation, stay within scope.

## Mark changes without losing edits

1. Compare the final text with the requested baseline. “第一次标色前” means the original unmarked version even after several later revisions. Compare content after ignoring known review wrappers.
2. Mark each changed word or phrase at the requested granularity. Mark a whole sentence only when requested or genuinely rewritten. Include inserted connectors and changed modifiers. Keep unchanged material in its normal style.
3. Follow existing review macros. Keep LaTeX groups balanced and leave structural commands, links, equations, and reference keys intact. Pure deletions have no surviving span to color. Use the agreed deletion convention or report them separately.
4. When accepting edits, remove only the indicated review wrappers. Preserve normal colors, citation styling, and every exception the author asks to keep.
5. For a partial revert, replace only the requested passage. Never reset the whole repository to recover one sentence.

## Build when requested

Honor the specified order if the user wants to inspect wording before any build. Use the existing project command, engine, and bibliography workflow when available. Check the build log for new errors, unresolved citations, undefined references, and layout warnings affecting the edited area. Inspect the changed pages and any explicit page, figure, or column targets if a renderer is available. Keep layout repairs within scope.

Return the current output file and the requested text or summary. Distinguish a successful build from visual inspection. If a build is blocked, report what was edited and the concrete blocker. Do not offer an older PDF as the updated output.
