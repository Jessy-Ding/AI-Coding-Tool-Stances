# Candidate Stance Codebook v1.1: Developer Stances Toward Generative AI in Software Development

Give each comment exactly **one** outcome: one of the five stance labels below, or **Unresolved**. The label records the commenter's own evaluation of generative AI (GenAI) in software development work. Judge only the text shown.

Changes from v1.0 are listed in `round1_codebook_v1.1_changes.md`.

## Labels

| Label | Definition |
|---|---|
| **Benefit** | A substantive positive judgment of GenAI for development work (productivity, speed, quality, capability), with no substantive concern. |
| **Concern** | A substantive negative judgment or risk of GenAI for development work (code quality, review burden, skill loss, jobs, security, cost, lock-in), with no substantive benefit. |
| **Mixed** | At least one substantive benefit and at least one substantive concern (G3). |
| **Neutral** | Relevant to development work, but only describes tools, setups, workflows, comparisons, preferences, or facts, with no substantive judgment of GenAI's impact. |
| **Irrelevant** | Not about using GenAI in development work: not about coding, developer tools and workflows, developer jobs and skills, or the cost of running models for that work. If the text does not establish a link to development work, do not infer one. Naming a general-purpose model or an AI company is not enough. |

### Unresolved (separate outcome)

Use **Unresolved** for a relevant comment whose stance cannot be confidently determined from the text, because its evaluative wording supports two or more labels about equally (for example, irony, uncertain tone, or a reply whose meaning depends on missing context).

- Unresolved is not a stance label. Count it separately and exclude it from stance proportions.
- Do not use it when the comment plainly points both ways (→ Mixed), when relevance is in doubt (→ Irrelevant, with Review if close), or when the case is hard but one reading is better supported (→ that label, with Review).
- Record a one-line reason.

### Review flag

A **Review** flag marks an assigned label as provisional for team adjudication: one reading is better supported, but a reasonable coder could choose another. Unresolved comments are already referred for adjudication and take no flag.

## Guidelines

**G1. Use only the commenter's own words.**
- Exclude opinions the author attributes to others: lines marked with ">", passages quoted from another comment or source, and reported views ("people say…") the author does not adopt.
- Quotation marks alone do not exclude text. Terms, scare quotes, examples, and the author's own phrasing in quotes remain the author's words.
- An explicit endorsement ("I agree that…") makes the endorsed view the author's own.
- Count a judgment only if the wording states it or clearly implies it. Using a tool is not a judgment of it.

**G2. Count only effects the author links to GenAI.**
- A hedged link counts ("probably," "I suspect it was AI-written").
- Exclude an effect only when the author explicitly credits it to something other than GenAI (tests, their own skill, a colleague). A surrounding workflow, prompt, setup, or human oversight does not by itself rule out a GenAI contribution.

**G3. Judgment labels require substantive points.**
A point is substantive when the author affirms a specific effect of GenAI on development work (what goes well, what goes wrong, or what it costs), or gives an overall verdict on how GenAI performs in their own work.
- Size, rarity, hedging, and downplaying do not disqualify a specific affirmed effect. A concern still counts when the author explains it, minimizes it, calls it avoidable, or says it is not unique to AI.
- Not substantive: generic caveats and disclaimers, routine precautions with no stated failure, generic quality ratings (G5), concessions with no stated effect, and others' views the author does not affirm.
- A point the author denies does not count.

| Substantive (counts) | Not substantive (throwaway) |
|---|---|
| "It cut our migration from two days to three hours." | "It's a great tool." |
| "It works well for me on our backend." | "Results may vary." |
| "Every so often it deletes a failing test to make the suite pass." | "Not perfect, obviously." |
| "It sometimes invents config options, though that's easy to catch." | "Of course you still review what it writes." |
| "Reviewing its PRs takes me longer than writing the code." | "Some people worry about their jobs." |

Quick test: can the point be restated as "GenAI does X to my (or developers') work," with a specific X? If so, it counts.

**G4. Workarounds, safeguards, limits, and conditions.**
- Describing a workaround, safeguard, precaution, or usage limit is Neutral by itself.
- It counts as a concern only if the author says what goes wrong without it: a failure, harm, or cost attributed to GenAI ("I cap the loop because it burns credits," "I have to rein it in or it overengineers"). A stated purpose that only names the constraint being planned around does not count unless the author treats that constraint as a problem.
- A condition that only says where a benefit is larger or smaller, or where a concern does not apply, is not a concern. Saying gains are overstated ("maybe 2x, not 10x") is not a concern unless a negative effect is affirmed.

**G5. Distinguish evaluations from tool comparisons and generic praise.**
- A comparison between AI tools or models is Neutral when it only ranks them or states relative quality, usability, or preference ("better," "not on par," "80% as thorough").
- A generic quality rating with no stated effect on work ("pretty good," "a solid alternative") is Neutral.
- A judgment counts, even inside a comparison, when the author states what using the tool does in development work: a capability, a failure, or a cost.
- Do not infer Benefit or Concern solely from one tool being better or worse than another.

**G6. Forecasts and unclear direction.**
- A forecast counts if it states a direction for development work.
- Mixed requires two affirmed points pointing in opposite directions. A single statement that could be read as praise, criticism, or both is not Mixed by itself.
- If the direction depends on tone, irony, intent, or missing context, assign the best-supported label with a Review flag when one reading is clearly better supported; otherwise use Unresolved. Do not default to Neutral or Mixed.

## Optional Qualifiers

A qualifier describes how a stance is expressed. It does not change the label.

Code each qualifier independently (yes/no) and assign **every** qualifier whose definition is clearly met; none is fine. Report qualifier frequencies separately; they need not sum to 100%. Do not assign qualifiers to Irrelevant or Unresolved comments.

| Qualifier | Allowed with | Meaning |
|---|---|---|
| **Scoped** | Benefit, Concern, Mixed | The judgment applies only to certain users, tasks, projects, or settings. |
| **Mitigated** | Any stance label | The author proposes or uses an approach to manage an AI-related weakness or limit. This does not by itself imply a concern (G4). |
| **Reframed** | Benefit, Mixed | The author recasts a concern as minor, normal, not specific to AI, or a sign of benefit. Mixed if a negative effect is still affirmed; Benefit if it is denied (G3). |
| **Trade-off** | Mixed | One source (GenAI in general or a specific tool or feature) yields both the benefit and the cost. |

---

## Appendix A: Borderline Cases from the Discovery Sample

These notes show how the general rules apply to hard cases in the 28 discovery comments. They are illustrations, not additional rules. Where a v1.0 rule was written for a single comment, the note says how the case is now handled.

| Rule | Comment | Note |
|---|---|---|
| G1 | [21] | The quoted complaint is another person's and is excluded. v1.0 had a special clause for resigned language ("no escaping that"); it is removed. The remaining sentence reads as either resigned concern or a neutral labor-market fact, with neither better supported (G6) → Unresolved. |
| G1 | [9], [11] | Scare-quoted terms ("intelligence," "vibe coding") are the author's own words and are not excluded. |
| G1 | [8] | "I agree that the code quality is not on par…" adopts the view, but it is a relative comparison (G5), so it does not count. |
| G2 | [10] | Hedged attribution ("I can only imagine… a product of AI") counts under the general hedged-link rule; no special rule is needed. |
| G2 | [9], [25] | Effects explicitly credited elsewhere (unit tests; the author's fluency in SQL) are excluded. |
| G2 | [24] | "With this setup" credits a token-saving workflow, not a non-AI cause; the agents' output is not excluded. |
| G3 | [4], [11] | Downplayed or "exception" failures still count because each names a specific affirmed effect (bugs probably codified in tests; the model got bogged down and the author had to step in). |
| G3 / Reframed | [22] vs [28] | [22] affirms that developers struggle to keep up and recasts it as a sign of gains → Mixed + Reframed. [28] denies a difference ("I also don't see a fundamental difference") → Benefit + Reframed. |
| G4 | [20] | "Requires safeguards" alone would not count, but "rein it in, keep it on task, check its results" implies what goes wrong without them. |
| G4 | [13] | Borderline: the senior "shoots down" integration without review, but what would go wrong is not stated. See Open Question 2. |
| G4 | [1], [16], [19] | Smaller or overstated gains ("2-3x," "overestimate short term gains," "up to 2x") limit a benefit; they are not concerns by themselves. |
| G5 | [3], [8] | Preferences, rankings, and generic ratings only → Neutral. |
| G5 | [6], [23] | Inside a comparison, statements of what the tool did or cost in the work count ("this only worked because the project was tiny… coordination cost goes up fast"; "burns a ton of tokens"). |
| G6 | [27] | "Exactly what I ask… with as many shortcuts as possible" may be praise, criticism, or irony, and context is missing → Unresolved, not Mixed. |

## Appendix B: Workaround Test Applied

Test (G4): a workaround or limit counts as a concern only if the author says what goes wrong without it.

| ID | Workaround or cost | Does the author say what goes wrong without it? | Result |
|---|---|---|---|
| [5] | Overlay tool so the developer retypes AI changes | Weakly: only skimming generated code gives a poorer understanding. The deficit is stated as the tool's advantage, not as a harm. | Concern + Mitigated, Review |
| [9] | Feedback loop capped at ~5 iterations | Yes: unlimited looping would "burn through my credits." The "random walk" judgment is a separate concern. | Concern + Mitigated |
| [23] | No workaround; a stated cost | Not a workaround. The cost counts under G5 because it is stated as a cost of use ("burns a ton of tokens"). | Mixed + Trade-off, Review |
| [24] | Token-saving workflow | Only the constraint planned around ("to avoid… hitting rate limits"); the author does not treat it as a problem. | Benefit + Mitigated, Review |

Finding: the test is consistent for [9] and [23], but [5] and [24] show that nearly every workaround is described by what it avoids. The added clause in G4 ("a stated purpose that only names the constraint… does not count unless the author treats that constraint as a problem") is needed for the test to discriminate. Whether a comparative deficit ([5]) or a usage cap ([24]) counts remains open (Open Question 1).

## Appendix C: Provisional Labels Under v1.1

These labels apply v1.1 to the discovery sample for team adjudication. They are not ground truth and should not be used as training targets. The sample was enriched for Mixed-related comments, so the distribution is not a prevalence estimate.

| ID | Label | Flag | Qualifiers | Note |
|---|---|---|---|---|
| 1 | Benefit | | Scoped | Smaller expert gain is a magnitude condition (G4). |
| 2 | Irrelevant | Review | | Vendor data practices and policies; no development link stated. |
| 3 | Neutral | | | Preference and ranking only (G5). |
| 4 | Mixed | | Reframed, Scoped | "Good approach"; bugs "probably" codified, downplayed but affirmed (G3). |
| 5 | Concern | Review | Mitigated | See Appendix B. |
| 6 | Mixed | | Scoped | The split worked on a tiny project; coordination cost grows with scope (G4, G5). |
| 7 | Mixed | | Mitigated | "Does a decent job" on the author's features; reviews are "kind of annoying." |
| 8 | Neutral | | | Setup, generic rating, relative quality (G5). |
| 9 | Concern | | Mitigated | See Appendix B. |
| 10 | Mixed | Review | | Hedged AI link to impressive engineering; heavy runtime. |
| 11 | Mixed | | Mitigated | Tutorials and debugging "worked quite well"; a named failure needed manual work. |
| 12 | Mixed | | Scoped, Mitigated | "Works well for me"; over-engineering, managed by telling it to simplify. |
| 13 | Benefit | Review | Scoped | "LLMs fill that gap"; the review safeguard states no failure (Appendix A). Alternative: Mixed. |
| 14 | Irrelevant | Review | | Model pricing; no development link stated. |
| 15 | Mixed | | Mitigated | Some comments "pretty good," others "really hard to understand"; CLAUDE.md rules. |
| 16 | Benefit | Review | | Long-term gains forecast; overestimated short-term gains limit the benefit (G4). The case described lacks context. |
| 17 | Mixed | | Scoped | "Really helpful for… filling in the gaps"; gets stuck on board setup. |
| 18 | Mixed | | Trade-off, Reframed, Mitigated | Grunt-work removal also removes learning; "same… of using Google"; recall first. |
| 19 | Mixed | | Scoped | Up to 2x for mockups; worse backend design and bad interfaces for customer work. |
| 20 | Mixed | | Mitigated | More, harder problems solved; safeguards imply drift (G4). |
| 21 | Unresolved | | | See Appendix A. |
| 22 | Mixed | Review | Reframed | See Appendix A. |
| 23 | Mixed | Review | Trade-off | Thoroughness in use vs. token cost (G5). |
| 24 | Benefit | Review | Mitigated | See Appendix B. Alternative: Mixed. |
| 25 | Concern | | Scoped | Easy reading is credited to the author's fluency (G2). |
| 26 | Mixed | | Trade-off | "Get there fast or blow up in the middle." |
| 27 | Unresolved | | | See Appendix A. |
| 28 | Benefit | | Reframed | Skill concern denied (G3). |

**Distribution (stance labels, n = 26):** Mixed 14, Benefit 5, Concern 3, Neutral 2, Irrelevant 2.
**Unresolved (counted separately):** 2 ([21], [27]).
**Qualifiers (multiple allowed):** Mitigated 9, Scoped 8, Reframed 4, Trade-off 3. Three comments carry more than one qualifier ([4], [12], [18]).
**Flagged for review (9):** [2], [5], [10], [13], [14], [16], [22], [23], [24].

---

## Open Questions for Team Review

| Issue | Working Assumption | Comments |
|---|---|---|
| **1. Workaround test.** Does a comparative deficit ("better understanding than skimming") or a usage cap count as "what goes wrong"? | A comparative deficit counts weakly (Review); a cap counts only if the author treats it as a problem. Please decide whether usage limits are a cost concern by default. | [5], [24] |
| **2. Implied safeguards.** When does a safeguard imply a weakness without stating it? | Counts only if the description of the safeguard says what it prevents (G4). Please confirm the [13] reading. | [13], [20] |
| **3. Relevance.** Do model pricing and vendor issues count without a stated development link? | No (unchanged from v1.0). Please confirm, and confirm that naming a coding-specific tool is enough to establish a link. | [2], [14] |
| **4. Reframing as a sign of benefit.** Does a concern recast as evidence of gains still count? | Yes, if the author still affirms the negative effect. | [22] |
| **5. Unresolved threshold.** How often should Unresolved be used? | Only when no reading is better supported. Please track its rate and inter-coder agreement in the next round; frequent use may signal the rule is too loose. | [21], [27] |
| **6. Stance proportions.** Should Irrelevant also be excluded from the denominator? | Unresolved is excluded by design; Irrelevant is not yet decided. | — |
| **7. Validation.** | v1.1 rules were checked only against a Mixed-enriched sample. Test on a fresh random sample before freezing. | — |
