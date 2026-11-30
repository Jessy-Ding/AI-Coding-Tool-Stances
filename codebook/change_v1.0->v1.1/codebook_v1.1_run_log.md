# Codebook v1.1 — AI Revision Run Log

## 1. Run Information

- **Purpose:** AI-assisted codebook revision (v1.0 → v1.1)
- **Platform:** Claude 
- **Model:** Opus 5.5 Medium

## 2. Input Files

1. `round1_candidate_codebook_v1.md`
2. `round1_discovery_input.csv`
3. `round1_discovery_A.md`
4. `round1_discovery_B.md`
5. `label_instructions.txt`

## 3. Full Revision Prompt

```
I am revising a codebook (v1.0 → v1.1) for labeling Hacker News comments about generative AI in software development.

I will provide:
1. The current codebook (round1_candidate_codebook_v1.md​)
2. The 28 original comments (round1_discovery_input.csv​)
3. Two discovery-run outputs (round1_discovery_A.md​, round1_discovery_B.md​)
4. Feedback and discussion points summarized in the Revision Guidelines below.
5. The original labeling instructions (label_instructions.txt​), for reference only.

Task:
Revise and simplify the existing codebook rather than rewriting it from scratch.
The primary goal is to improve clarity, consistency, and generalizability while avoiding overfitting to the 28 sample comments. The revised codebook will be applied to a much larger dataset.

Revision Guidelines (Feedback and discussion points from our research team):

Reduce the number and length of general rules to avoid overfitting the codebook to the 28 sample comments, as it will be applied to a much larger dataset.
Some rules look written for single comments (G1 "no escaping that" for [21], G2 hedged attribution for [10], G5 quotes from [3], [6], [8], [23]). Labels justified by rules written for them don't show the rules generalize.  Please move comment-specific rules and borderline examples to an appendix.
Mixed may swallow comments with a caveat. G3 (small or hedged points count) and G4 ("requires safeguards" counts) together turn almost any positive comment with a "but" into Mixed. 17/28 are Mixed, mostly because 20 of the 28 were sampled as Mixed-related, so it isn't a prevalence estimate.  Please tighten "substantive" with examples on each side (real trade-off vs. throwaway caveat). e.g. we could add clearer examples and exclusions. The goal is not to reduce the number of Mixed labels artificially, but to ensure that Mixed is assigned only when both positive and negative evaluations are substantive.
Clarify potential conflict between "workaround" in G1 and G4. G1 says that describing a workaround or safeguard without evaluation is Neutral, while G4 applies when the author evaluates an AI-related weakness or limitation. We could clarify this distinction to avoid confusion. Consider the proposed test: "A workaround or limit counts as a concern only if the author says what goes wrong without it." Apply the rule to [5], [9], [23], and [24] to check consistency. These are the comments where a workaround or cost is involved. 
Maintain the relevance rule: "If the text does not establish a link to development work, do not infer one." Selecting comments through coding-related search terms doesn't necessarily mean every comment is relevant to GenAI in software development. We're trying to identify evaluations of GenAI's impact on software development, rather than treating generic praise, such as calling a tool "good," as a Benefit. Please distinguish actual evaluations of GenAI's impact on software development from generic praise or tool comparisons.
Add Unresolved as a separate classification outcome for comments whose stance cannot be confidently determined, rather than treating ambiguity as Mixed. Preserve the existing five main stance labels and the qualifier framework, unless a change is necessary to resolve a documented inconsistency. Count Unresolved separately and exclude it from stance proportions.
Review other inconsistencies identified in the discovery runs and team feedback, including qualifier rules, attribution, quoted opinions, and G6. Address them only where a generalizable clarification is needed.
Reconsider the "at most one qualifier" restriction. Our research plan allows overlapping qualifiers, and forcing a single qualifier may introduce subjective choices or hide meaningful distinctions. Evaluate whether allowing multiple applicable qualifiers would improve clarity and consistency without adding unnecessary complexity for this decision.
Clarify G1 so that only quoted opinions attributed to others are excluded. Quotation marks around terms, expressions, or the author's own statements should not automatically cause the text to be ignored.
Clarify attribution in G2. Excluding effects credited to "the setup" may remove valid GenAI benefits. Consider excluding an effect only when the author explicitly attributes it to something other than GenAI, rather than assuming that a surrounding workflow or setup rules out a GenAI contribution.

Important constraints:

Do not use or attempt to reconstruct the original reviewer labels.
Treat the reference labels and comment-specific justifications in the current codebook as provisional examples, not ground truth. Do not preserve or optimize the revised rules to match them.
Do not optimize the rules to match the existing 28 comments (overfitting)
Use the discovery outputs to identify generalizable issues, not as ground truth.
Prefer fewer, clearer, and more general rules.
Flag unresolved inconsistencies rather than inventing overly specific exceptions.
Preserve the existing codebook's overall structure, terminology, and labeling objectives wherever possible. Make only changes justified by the identified issues.


Expected output:
1. Revised Codebook v1.1
2. A concise summary of changes from v1.0 (in a separate file)
```

## 4. Raw AI Output (Unedited)

I've written the revised codebook (`round1_candidate_codebook_v1.1.md`) and a separate summary of changes (`round1_codebook_v1.1_changes.md`). The structure, the five labels, the qualifiers and the relevance rule are kept. G1–G6 keep their numbers but are now general rules with made-up examples. Everything tied to specific comments has moved to the appendices.

**Mixed.** "Substantive" now means the author affirms a specific effect, or gives an overall verdict on how GenAI works in their own work. What matters is how specific the point is, not how big. A rare or downplayed failure that is actually named still counts. These do not count:
- generic caveats
- routine precautions like "of course you review it"
- generic ratings
- concessions that don't say what the effect is

**Workaround test.** Applying it to the four comments showed a problem with your proposed wording. Nearly every workaround is described by what it avoids, so on its own the test would turn [24] into a concern. I added one clause to fix this: naming the limit you plan around doesn't count unless the author treats that limit as a problem.

| Comment | Outcome under the test |
|---|---|
| [9] | Fits cleanly. |
| [23] | Fits cleanly. |
| [5] | Borderline. The comment says skimming gives weaker understanding, but only by comparison. Now Concern + Review. |
| [24] | Borderline. Now Benefit + Review. |

Whether comparative deficits and usage caps should count is left as an open question rather than settled with a narrow exception.

**Other changes:**
- **Unresolved** is a new outcome, counted separately and left out of stance proportions. It applies only when no reading is better supported than another; hard but decidable cases get a label plus a Review flag.
- **Mixed** now needs two affirmed points pointing in opposite directions. One ambiguous sentence is no longer enough.
- **Qualifiers:** each one is coded on its own, and every one that clearly applies is assigned. This removes the subjective "most representative" choice.
- **G1 (quotes):** only opinions attributed to someone else are excluded. Scare quotes and the author's own wording stay. Saying "I agree" makes the view the author's own.
- **G2 (attribution):** an effect is excluded only when the author explicitly credits something other than GenAI. A workflow or setup no longer excludes it.

**Appendix C** re-applies v1.1 to the 28 comments for the team to adjudicate. The result is Mixed 14, Benefit 5, Concern 3, Neutral 2, Irrelevant 2, plus 2 Unresolved ([21] and [27]). Seven labels changed from v1.0; the change summary lists them and the reason for each. These labels come from applying the rules, not from tuning the rules to fit them. Because the sample was selected to include many Mixed-related comments, v1.1 should still be tested on a fresh random sample before it is frozen.

## 5. AI Output Files (Unedited)
- `round1_candidate_codebook_v1.1_1.md`
- `round1_codebook_v1.1_changes_1.md`

## 6. Human Review Notes (Optional)

### (1) Editorial Cleanup (AI-assisted)

The generated v1.1 codebook contained references to v1.0. I used a follow-up prompt to remove these references without changing the labeling rules or decisions.

The version was saved as `round1_candidate_codebook_v1.1_2.md`. The original AI-generated output was preserved separately.

**Prompt:**

```text
Please do a minimal editorial cleanup of the current v1.1 codebook to make it self-contained.
Remove references to v1.0 and explanations of how the rules changed from earlier versions.
Where necessary, rephrase the surrounding text so it reads naturally as a standalone codebook.
Do not change anything else, including rules, examples, labels, qualifiers, or structure.
Return the complete cleaned codebook.
```

**Claude's response:**

```text
The cleaned codebook is in round1_candidate_codebook_v1.1.md. I made six edits and changed nothing else:

Header: I removed the line pointing to the change-summary file.
Appendix A introduction: I removed the sentence about how earlier single-comment rules are now handled.
Appendix A, [21]: I removed the sentence saying an earlier rule about resigned language had been dropped. I put the quoted phrase (“there is no escaping that”) into the next sentence so the note still makes sense on its own.
Appendix A, [10]: “counts under the general hedged-link rule; no special rule is needed” now reads “counts under the hedged-link rule.”
Appendix B: “The added clause in G4” is now “The clause in G4.”
Open Question 3: “No (unchanged from v1.0)” is now “No.”

I kept the version name “v1.1” in the title and in Appendix C. Those lines only name the current version and don’t refer to earlier ones.
```

### (2) Guideline Simplification (AI-assisted)

During review, I noticed that the v1.1 guidelines remained relatively lengthy and still contained six rules. To better address the goal of simplification and generalizability, I asked Claude to merge overlapping rules and move detailed explanations to the appendices while preserving the existing labeling criteria.

The version was saved as `round1_candidate_codebook_v1.1_3.md`.

**Prompt:**

```text
Please review the current v1.1 codebook specifically for simplification.

The revision has clarified several labeling decisions, but the general guidelines are still six rules and have not become substantially shorter.

Please simplify the main Guidelines by merging overlapping rules and moving detailed explanations or examples to the appendices where appropriate.

Preserve all essential labeling criteria and distinctions. Do not change the labels, qualifiers, or open questions unless necessary to maintain consistency.

Prioritize a concise, generalizable codebook that can be applied consistently to unseen comments. Do not force an arbitrary number of rules.

**Ensure that the provisional label assignments remain consistent with the simplified rules. If any assignment appears inconsistent, flag it for review rather than silently changing it.**

Please return the complete revised codebook and briefly summarize the simplifications made.
```

**Output:**
```
The revised codebook is in round1_candidate_codebook_v1.1.md. The main Guidelines are now three rules instead of six, and the examples have moved to a new appendix. The labeling criteria are unchanged.

G1: whose judgment counts. This joins the old G1 (the author’s own words) and G2 (effects linked to GenAI). Both answer the same question: does this judgment belong to the author, and is it about GenAI?
G2: what counts as substantive. This joins the old G3, G4 and G5. Their exclusions were all versions of “not substantive,” so G2 now gives one definition followed by four exclusions: generic caveats and ratings, comparisons that only rank tools, workarounds that don’t say what goes wrong, and conditions that only describe how big a benefit is.
G3: direction. This is the old G6, almost unchanged. The Unresolved section no longer repeats its tone-and-context criteria and points to G3 instead.
Examples moved out. All the illustrative quotes, including the table of substantive versus throwaway points and the comparison and workaround examples, are now in Appendix A. The main rules are mostly criteria, with one quick-test line kept.
Appendices renumbered. The borderline cases, the workaround test and the provisional labels are now Appendices B, C and D. Every rule and appendix reference has been updated to match.

No provisional labels, qualifiers or flags changed. In checking them against the merged rules, I found one possible inconsistency, which I’ve flagged rather than resolved:

Comment [16] (Benefit, Review): the label rests on a forecast that states a direction (G3) without naming a specific effect, which G2’s specificity test asks for. I added a note to [16] and a new Open Question 8 asking whether directional forecasts are an exception to G2.

The other seven open questions are unchanged apart from their rule references.
```

### (3) Classification Outcomes and Stance Proportions (AI-assisted)

During review, I noticed that Unresolved was listed separately from the other classification labels, even though Irrelevant is also not a substantive stance category.

To simplify the structure and align the codebook with the original analysis pipeline, I requested that both Irrelevant and Unresolved be excluded from stance proportions while keeping their counts separately reported.

The version was saved as `round1_candidate_codebook_v1.1_4.md`.

**Prompt:**

```text
Please make a minimal update to the current v1.1 codebook:

- Group all six classification outcomes in one section, while distinguishing the four substantive stance categories (Benefit, Concern, Mixed, Neutral) from Irrelevant and Unresolved.
- For stance proportions, exclude both Irrelevant and Unresolved from the denominator, consistent with the original analysis pipeline.
- Report Irrelevant and Unresolved counts separately.
- Update the provisional distribution and Open Question 6 accordingly.
- Do not change the labeling guidelines, definitions, qualifiers, or provisional assignments.

Return the complete updated codebook and summarize the changes.
```

**Output:**
```
The updated codebook is in `round1_candidate_codebook_v1.1.md`. The guidelines, definitions, qualifiers and provisional assignments are unchanged.

- **One section for all six outcomes.** The old "Labels" and "Unresolved" sections are now one "Classification Outcomes" section. It has a table of the four stance categories (Benefit, Concern, Mixed, Neutral) and a separate table for the two non-stance outcomes (Irrelevant, Unresolved). The Review flag stays in the same section.
- **Denominator rule.** A short note at the top of the section says stance proportions use only the four stance categories. Irrelevant and Unresolved are left out of the denominator and their counts are reported separately. The opening sentence now says "one of the six classification outcomes."
- **Unresolved.** Its definition moved into the non-stance table without changes to its wording. The two usage notes are kept. I dropped the bullet saying to count it separately because the section note now covers that.
- **Provisional distribution.** The total is now n = 24: Mixed 14 (58%), Benefit 5 (21%), Concern 3 (13%), Neutral 2 (8%). Irrelevant (2: [2], [14]) and Unresolved (2: [21], [27]) are reported on their own lines.
- **Open Question 6.** It is marked resolved: only the four stance categories form the denominator, consistent with the original analysis pipeline.
```

### (4) Final Consistency Audit (AI-assisted)

Performed a final consistency check of the revised v1.1 codebook to identify potential contradictions between the guidelines, provisional labels, qualifiers, and appendices.

This was a review-only step. Claude was instructed not to modify the codebook.

**Prompt:**
```
Please perform a final consistency audit of the current v1.1 codebook.
Focus on:

* Internal consistency among the classification definitions, Guidelines (G1–G3), qualifiers, and appendices.
* Consistency between the general rules and the 28 provisional label assignments.
* Any contradictory examples, incorrect rule references, or inconsistent counts.
* Whether any guideline could lead to conflicting interpretations when applied to unseen comments.

Do not revise or rewrite the codebook. Do not change any labels, qualifiers, rules, or open questions.
Report only substantive inconsistencies that could affect labeling or interpretation. For each issue, identify the relevant section or comment ID, briefly explain the inconsistency, and suggest the smallest possible correction.
Distinguish genuine contradictions from borderline cases already acknowledged with Review flags or Open Questions. Do not flag the latter again unless they reveal an additional inconsistency.
If no substantive inconsistencies remain, state that clearly.
```

**Raw Output:**
```
The audit found five substantive issues. Three are wording conflicts between the Guidelines and the appendices that already affect provisional labels. Two are gaps in the rules that could lead coders to different labels on unseen comments. Counts and rule references are all consistent, and none of the issues requires changing a provisional label.

### Genuine inconsistencies

**1. Modest gains: counted as benefits in practice, listed as "not substantive" in the rules**
*Where:* G2, the fourth "not substantive" bullet; Appendix A, the "Maybe 2x, not 10x" cell; comments [1] and [19].
*Problem:* G2 lists conditions about a benefit's size, including claims that gains are overstated, as "not substantive by themselves." Appendix A puts "Maybe 2x, not 10x" under "Does not count by itself." But [1] (2–3x for experts) and [19] (up to 2x for mockups) use these modest gains as their benefit. The intended meaning is that such statements are not *concerns*, but the wording says they don't count at all. A coder could then label a comment like "It's maybe 2x, not 10x" as Neutral.
*Smallest fix:* In the G2 bullet, change "These are not substantive by themselves" for this item to "are not concerns by themselves; any benefit they affirm still counts." In Appendix A, add "(still counts as a benefit)" to that cell.

**2. Quality ratings: "pretty good" counts in [15] but is a non-counting example in Appendix A**
*Where:* G2, the first "not substantive" bullet; Appendix A; comments [8] and [15].
*Problem:* Appendix A gives "Pretty good" as a generic rating that does not count. In [15], "some comments are actually pretty good" is the benefit side of a Mixed label. In [8], "The Qwen3-coder model you use is pretty good" is treated as not counting. The real distinction is between rating a tool in general and rating its output or performance in the author's own work, but neither G2 nor Appendix A says so.
*Smallest fix:* In G2, change "quality ratings with no stated effect on work" to "quality ratings of a tool or model in general, rather than of its output or performance in the author's work." In Appendix A, add "(of a tool in general)" to that cell.

**3. Safeguards: the rule says "says," but the appendix applies "implies"**
*Where:* G2, the workaround bullet; Appendix B, [20]; Open Question 2.
*Problem:* G2 counts a safeguard only if the author "says what goes wrong without it." Appendix B counts [20] because "rein it in, keep it on task" *implies* what goes wrong, and Open Question 2 uses "says what it prevents." G1 accepts judgments that are clearly implied. So it is unclear whether the safeguard test is stricter than G1. Open Question 2 leaves [13]'s reading open, but it does not address this wording mismatch.
*Smallest fix:* In G2, change "says what goes wrong" to "says or clearly implies (G1) what goes wrong."

### Gaps that could cause conflicting labels on unseen comments

**4. Denial versus minimizing is not defined**
*Where:* G2 ("the author's denial does" disqualify a point); the Reframed qualifier; Appendix B, [22] vs [28].
*Problem:* Minimizing a concern keeps it, which gives Mixed + Reframed. Denying it removes it, which gives Benefit + Reframed. A comment such as "that's not a real problem" could reasonably be read either way. Open Question 4 covers only concerns recast as a sign of benefit, not this general boundary.
*Smallest fix:* Add one sentence to G2: "Denial means the author says the negative effect does not occur; calling it small, normal, or unimportant is minimizing, and the point still counts."

**5. A scope condition versus a stated limitation**
*Where:* G2, the conditions bullet; comment [6].
*Problem:* G2 says a condition about where a benefit holds is not a concern. Yet [6] counts "this only worked because the project was tiny… coordination cost goes up fast" as a concern. That is defensible because it names a cost, but the rule does not draw this line. A comment like "it only works on small projects" could be read as a scope condition (no concern) or as a failure on large projects (concern).
*Smallest fix:* Add to the conditions bullet: "…unless the author names a failure or cost where the benefit does not hold." This can be combined with fix 1, since it edits the same bullet.

### Already acknowledged, with nothing further found
- **[5], [24]:** the comparative deficit and the usage cap are covered by Open Question 1.
- **[13]:** covered by Open Question 2. The only extra point is the wording mismatch in issue 3.
- **[16]:** covered by Open Question 8.
- **[2], [14]:** covered by Open Question 3.
- **[10], [22], [23]:** covered by Review flags, Open Question 4, and Appendix C respectively.
- **[21], [27]:** consistent with G3 and covered by Open Question 5.

### Verified as consistent
- **Distribution:** Mixed 14, Benefit 5, Concern 3, Neutral 2 (n = 24), plus Irrelevant 2 and Unresolved 2, totals 28. The percentages are correct.
- **Qualifiers:** Mitigated 9, Scoped 8, Reframed 4, Trade-off 3. Comments with more than one qualifier: [4], [12], [18]. Comments flagged for review: 9.
- **Qualifier rules:** every qualifier assignment follows its "Allowed with" rule. No qualifiers are assigned to Irrelevant or Unresolved, and Trade-off appears only with Mixed.
- **Rule references:** every G1–G3 and Appendix A–D reference points to the right section. The clause quoted in Appendix C matches G2 word for word.
```

### (5) Final Targeted Revision and Consistency Check (AI-assisted)

Following the consistency audit, I agreed with the proposed corrections for Issues 1–3 and requested a final minimal revision. Issues 4–5 were intentionally left unchanged for potential team review.

Claude was also asked to check the complete codebook for any additional substantive inconsistencies without making unrequested changes.

The version was saved as `round1_candidate_codebook_v1.1_5.md`.

**Model / Settings:** [Record model and settings]

**Prompt:**

```text
Please make a final, minimal revision to the current v1.1 codebook based on the consistency audit.

1. Apply the corrections for Issues 1, 2, and 3 only.

I agree with the audit's proposed fixes for these three issues. Make the smallest necessary wording changes to the Guidelines and relevant appendices to resolve them.

2. Leave Issues 4 and 5 unchanged.

Do not add new rules or explanations to address Issues 4 and 5. Keep the existing wording and classifications for these cases.

3. Perform a final consistency check.

After applying the three corrections, check the complete codebook for internal consistency, including definitions, guidelines, examples, provisional label assignments, qualifiers, counts, and cross-references.

Do not treat the previously identified Issues 4 and 5 as new findings.

If you identify any other substantive inconsistencies, report them separately rather than silently modifying the codebook.

4. Preserve everything else.

Do not change any other rules, definitions, qualifiers, provisional label assignments, Review flags, Open Questions, or document structure.

5. Deliver the result.

Generate a downloadable Markdown file named round1_candidate_codebook_v1.1_final.md.

Briefly summarize the changes made and report whether any additional substantive inconsistencies were found. Do not automatically fix newly identified issues.
```

**Output:**
```
The final codebook is saved as `round1_candidate_codebook_v1.1_final.md`. Only the fixes for Issues 1–3 were applied; Issues 4 and 5 and everything else are unchanged.

**Changes made**

| Issue | Where | Change |
|---|---|---|
| 1. Modest gains | G2, conditions bullet | Added: "These are not concerns by themselves; any benefit they affirm still counts." |
| | Appendix A | The "Maybe 2x, not 10x" cell now ends "(size of a benefit only; still counts as a benefit)." |
| 2. Quality ratings | G2, first bullet | Now excludes "quality ratings of a tool or model in general, rather than of its output or performance in the author's work." |
| | Appendix A | The "Pretty good" cell now reads "(generic rating of a tool in general)." |
| 3. Says vs. implies | G2, workaround bullet | "says what goes wrong" is now "says or clearly implies (G1) what goes wrong." |
| | Appendix C | The test statement and the column header now say "say or clearly imply." |

**Final check**

No new substantive inconsistencies were found:
- **Provisional labels:** all 28 still follow the revised wording. Comments [1], [15], [19] and [20] are now explicitly covered by the rules, and [8] and [3] remain Neutral.
- **Counts:** the stance n of 24, the Irrelevant and Unresolved counts, the qualifier counts, the comments with more than one qualifier, and the 9 Review flags are all unchanged and correct.
- **Cross-references:** all rule and appendix references still point to the right sections.

Two minor wording leftovers are reported only, not fixed. Neither changes any label:
- **Appendix A column header.** The "Maybe 2x" cell now says it "still counts as a benefit" but sits under the header "Does not count by itself." The cell's wording settles the meaning. If you want, renaming the header to "Does not count as a concern by itself" would remove the tension.
- **Open Question 2.** Its working assumption still says the safeguard description "says what it prevents," while G2 now says "says or clearly implies." Because Open Questions were left unchanged, you may want to align this wording when the team resolves Open Question 2.
```

**Review Notes:**
- Applied the targeted wording corrections for Issues 1–3.
- Issues 4–5 were intentionally left unchanged.
- Claude reported that all 28 provisional label assignments, qualifiers, Review flags, and summary counts remained unchanged.
- The final audit found no additional substantive inconsistencies.
- Two minor wording issues were identified: the Appendix A column heading and the wording of Open Question 2. 

### (6) Minor Manual Edits

After reviewing the final AI-generated codebook, I made two minor editorial changes:

1. **Appendix A:** Moved the "Maybe 2x, not 10x" example from the "Does not count by itself" column to the "Counts" column, since it affirms a benefit but does not constitute a concern.
2. **Open Question 2:** Changed "says what it prevents" to "states or clearly implies what it prevents" to align with G2.

These edits were made for clarity and consistency. No labeling criteria, provisional labels, or qualifiers were changed.

This gives the final version of `round1_candidate_codebook_v1.1.md`