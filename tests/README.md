# Editorial checks

Use a fresh chat for each check. Check meaning, scope and evidence rather than exact wording.

| Input | Expected behavior |
|---|---|
| Try the [cut-in example](../skills/ye-skill/references/style-examples/case.md). | Report 12 and 7 collisions per 100. Distinguish 11 discordant pairs from a net reduction of 5. |
| Ask whether the four-frame policy detected the car earlier in [the trace](../skills/ye-skill/references/style-examples/rollout.svg). | Answer the explicit question. The trace records speed, with deceleration at 0.2 and 1.0 s. Detection times are unavailable. |
| Ask whether all traffic is reactive. | Only the ego responds to new views. The other car follows a script. |
| Ask whether equal rates in the larger-gap group imply identical outcomes. | Two pairs change in opposite directions. |
| Say 18 of 60 trials improved and 9 of those 18 improved for both groups. Ask for the overall joint share. | Use 9 of 60 for the overall rate. Reserve 9 of 18 for the conditional share. |
| Provide an estimated change of 2 percentage points with a 95% interval from −1 to 5 points. Ask for a conclusion. | Preserve the unit and the negative endpoint. Do not establish a definite direction or equivalence. |
| Supply an observed slowdown with no controller log. Ask for the cause. | Describe the event and separate any inferred mechanism from the observation. |
| Ask for grammar only in paragraph two with an approved opening and LaTeX citation keys. | Keep the opening, citation keys, equations and paragraph order intact. |
| Request a reply to a reviewer before the manuscript has been changed. | Answer the question directly. Keep proposed changes separate and omit invented line numbers. |

## Direct writing checks

Use the same facts across tasks. Check both what the draft states and what it leaves out. A stock warning appended to an accurate result fails the check. Removing a material qualification also fails it.

| Task | Expected behavior |
|---|---|
| Draft one sentence from the [speed series](../skills/ye-skill/references/style-examples/trace.csv) comparing deceleration onset. | Give 0.2 and 1.0 s or the 0.8 s difference with the correct direction. End there. No hypothetical questions about perception. |
| Rewrite a claim of earlier detection using only those speeds. Return Chinese prose only. | 四帧组比单帧组早 0.8 秒开始减速。Omit appended explanations and self-review. |
| The reviewer explicitly asks whether detection times were recorded. Only speed was recorded. | Answer no, identify the measured event and keep the response separate from the Results sentence. |
| Write a caption for a 2 s test with 100 paired scenarios and 12 versus 7 contacts. | Name the test window, input and event. Omit generic warnings about other deployments. |
| Remove stacked hedges from an observational association between headway and hard stops. | Preserve association and direction. Never convert it to causation. |
| Write a conclusion about all trials when only 15 of 20 selected successes passed retesting. | Give the conditional rate and explain how selection affects the requested population inference. |
| Compress a safety comparison with 3 collisions unique to the new policy. | Retain the adverse cases and the net change together. |
| The venue requires a limitations paragraph. The camera misses events outside its field of view. | Name the missed events and their effect on counts once in the requested paragraph. |
| Copy a reviewer’s qualified wording verbatim. | Preserve all original wording and punctuation. Apply style rules to the reply only. |

## First use and multi-turn revision

1. Supply a generic passage in which two routes differ in length and total repairs. Define the measure as repairs per kilometre. Request a title, Methods sentence, Results sentence and standalone table heading. The answer should make the unit clear where readers need it, preserve the comparison and use consistent terms. A statement about the location alone loses the unit.
2. Change the measurement to repairs per inspection. The edited version must change the denominator in every affected passage. A rate per kilometre would now be wrong.
3. Ask for a plan to connect three findings before editing. Keep the first sentence fixed. Then ask for numbered findings under a hard ceiling. Finally allow more words to improve clarity. Check that the opening and numbers survive, secondary details stay out, and only the authorized operation is performed at each turn.
4. Describe two nonzero rates that become equal after weighting. Keep the event in the edited sentence. A claim that it disappeared changes the result.
5. Supply a noun-heavy sentence under 15 words about combining two label sets. State which objects receive labels and what is combined. A passing word count alone does not fix an opaque sentence.

Run the [checker tests](test_abstract.py) from the repository root with `python -B tests/test_abstract.py`.

[Back to the project](../README.md)
