# Candidate Stance Codebook v1.2: Developer Stances Toward Generative AI in Software Development

Give each comment exactly **one** of the six classification outcomes below. The outcome records the commenter's own evaluation of generative AI (GenAI) in software development work. Judge only the text shown.

## Classification Outcomes

The six outcomes are four **stance categories** (Benefit, Concern, Mixed, Neutral) and two **non-stance outcomes** (Irrelevant, Unresolved). Stance proportions are computed over the four stance categories only. Irrelevant and Unresolved are excluded from the denominator and their counts are reported separately.

### Stance categories

| Label | Definition |
|---|---|
| **Benefit** | A substantive positive judgment of GenAI for development work (productivity, speed, quality, capability), with no substantive concern. |
| **Concern** | A substantive negative judgment or risk of GenAI for development work (code quality, review burden, skill loss, jobs, security, cost, lock-in), with no substantive benefit. |
| **Mixed** | At least one substantive benefit and at least one substantive concern (G2). |
| **Neutral** | Relevant to development work, but expresses no substantive benefit or concern about GenAI. Includes descriptions, explanations, questions, comparisons, preferences, or factual observations about tools, setups, or workflows. A comment that states a benefit or concern is not Neutral, even if it also describes tools or workflows. If the direction is unclear, use Unresolved. |

### Non-stance outcomes

| Outcome | Definition |
|---|---|
| **Irrelevant** | Not about using GenAI in development work: not about coding, developer tools and workflows, developer jobs and skills, or the cost of running models for that work. If the text does not establish a link to development work, do not infer one. Naming a general-purpose model or an AI company is not enough. |
| **Unresolved** | A relevant comment whose stance cannot be confidently determined from the text, because its evaluative wording supports two or more labels about equally (G3). |

For Unresolved:
- Do not use it when the comment plainly points both ways (→ Mixed) or when relevance is in doubt (→ Irrelevant, with Review if close).
- Record a one-line reason.

### Review flag

A **Review** flag marks an assigned label as provisional for team adjudication: one reading is better supported, but a reasonable coder could choose another. Unresolved comments are already referred for adjudication and take no flag.

## Guidelines

Examples for each guideline are in Appendix A.

**G1. Count only the author's own judgments of GenAI.**
- Exclude views the author attributes to others (">" lines, passages quoted from another comment or source, reported views the author does not adopt). Quotation marks alone do not exclude text, and an explicit endorsement adopts a view.
- Count a judgment only if the wording states it or clearly implies it. Using a tool is not a judgment of it.
- Count an effect only if the author links it to GenAI; a hedged link counts. Exclude an effect only when the author explicitly credits it to something other than GenAI. A surrounding workflow, prompt, setup, or human oversight does not by itself rule out a GenAI contribution.

**G2. Count only substantive points.**
A point is substantive when the author affirms a specific effect of GenAI on development work (what goes well, what goes wrong, or what it costs), or gives an overall verdict on how GenAI performs in their own work. Size, rarity, hedging, downplaying, or saying it is avoidable or not unique to AI do not disqualify a point; the author's denial does.

These are not substantive by themselves:
- Generic caveats, disclaimers, and concessions with no stated effect on work, and quality ratings of a tool or model in general, rather than of its output or performance in the author's work.
- Comparisons that only rank AI tools or state relative quality, usability, or preference. What a tool does or costs in the work still counts inside a comparison; do not infer Benefit or Concern solely from one tool being better or worse than another.
- Workarounds, safeguards, precautions, and usage limits, unless the author says or clearly implies (G1) what goes wrong without them. Naming the constraint being planned around is not enough unless the author treats it as a problem.
- Conditions that only say where a benefit is larger or smaller (including claims that gains are overstated) or where a concern does not apply. These are not concerns by themselves; any benefit they affirm still counts.

Quick test: can the point be restated as "GenAI does X to my (or developers') work," with a specific X? If so, it counts.

**G3. Assign a direction only when the text supports it.**
- A forecast counts if it states a direction for development work.
- Mixed requires two affirmed points in opposite directions. A single statement that could be read as praise, criticism, or both is not Mixed by itself.
- If the direction depends on tone, irony, intent, or missing context, assign the best-supported label with a Review flag when one reading is clearly better supported; otherwise use Unresolved. Do not default to Neutral or Mixed.

## Optional Qualifiers

A qualifier describes how a stance is expressed. It does not change the label.

Code each qualifier independently (yes/no) and assign **every** qualifier whose definition is clearly met; none is fine. Report qualifier frequencies separately; they need not sum to 100%. Do not assign qualifiers to Irrelevant or Unresolved comments.

| Qualifier | Allowed with | Meaning |
|---|---|---|
| **Scoped** | Benefit, Concern, Mixed | The judgment applies only to certain users, tasks, projects, or settings. |
| **Mitigated** | Any stance label | The author proposes or uses an approach to manage an AI-related weakness or limit. This does not by itself imply a concern (G2). |
| **Reframed** | Benefit, Mixed | The author recasts a concern as minor, normal, not specific to AI, or a sign of benefit. Mixed if a negative effect is still affirmed; Benefit if it is denied (G2). |
| **Trade-off** | Mixed | One source (GenAI in general or a specific tool or feature) yields both the benefit and the cost. |

---

## Appendix A: Examples for the Guidelines

The examples below are invented.

**G1. Whose judgment, and linked to what.**

| Counts as the author's | Does not count |
|---|---|
| Scare quotes, terms, examples, or the author's own phrasing in quotation marks | Lines marked with ">"; passages quoted from another commenter |
| "I agree that…" (endorsement adopts the view) | "People say…" (a view the author does not adopt) |
| Hedged links: "probably," "I suspect it was AI-written" | Effects explicitly credited to tests, the author's own skill, or a colleague |

**G2. Substantive versus throwaway points.**

| Substantive (counts) | Not substantive (throwaway) |
|---|---|
| "It cut our migration from two days to three hours." | "It's a great tool." |
| "It works well for me on our backend." | "Results may vary." |
| "Every so often it deletes a failing test to make the suite pass." | "Not perfect, obviously." |
| "It sometimes invents config options, though that's easy to catch." | "Of course you still review what it writes." |
| "Reviewing its PRs takes me longer than writing the code." | "Some people worry about their jobs." |

**G2. Comparisons, workarounds, and conditions.**

| Counts | Does not count by itself |
|---|---|
| "It reads the whole codebase before editing" (what the tool does, even inside a comparison) | "Better," "not on par," "80% as thorough" (relative quality only) |
| "It got stuck"; "it burns through tokens" (failure or cost in use) | "Pretty good," "a solid alternative" (generic rating of a tool in general) |
| "I cap the loop because it burns credits"; "I have to rein it in or it overengineers" (says what goes wrong) | "I plan in another tool to stay within the daily limit" (names only the constraint) |
| "Maybe 2x, not 10x"; "gains are smaller for experts" (size of a benefit only; still counts as a benefit) | |

## Appendix B: Borderline Cases from the Discovery Sample

These notes show how the general rules apply to hard cases in the 28 discovery comments. They are illustrations, not additional rules.

| Rule | Comment | Note |
|---|---|---|
| G1 | [21] | The quoted complaint is another person's and is excluded. The remaining sentence ("there is no escaping that") reads as either resigned concern or a neutral labor-market fact, with neither better supported (G3) → Unresolved. |
| G1 | [9], [11] | Scare-quoted terms ("intelligence," "vibe coding") are the author's own words and are not excluded. |
| G1 | [8] | "I agree that the code quality is not on par…" adopts the view, but it is a relative comparison (G2), so it does not count. |
| G1 | [10] | Hedged attribution ("I can only imagine… a product of AI") counts under the hedged-link rule. |
| G1 | [9], [25] | Effects explicitly credited elsewhere (unit tests; the author's fluency in SQL) are excluded. |
| G1 | [24] | "With this setup" credits a token-saving workflow, not a non-AI cause; the agents' output is not excluded. |
| G2 | [4], [11] | Downplayed or "exception" failures still count because each names a specific affirmed effect (bugs probably codified in tests; the model got bogged down and the author had to step in). |
| G2 / Reframed | [22] vs [28] | [22] affirms that developers struggle to keep up and recasts it as a sign of gains → Mixed + Reframed. [28] denies a difference ("I also don't see a fundamental difference") → Benefit + Reframed. |
| G2 | [20] | "Requires safeguards" alone would not count, but "rein it in, keep it on task, check its results" implies what goes wrong without them. |
| G2 | [13] | Borderline: the senior "shoots down" integration without review, but what would go wrong is not stated. See Open Question 2. |
| G2 | [1], [16], [19] | Smaller or overstated gains ("2-3x," "overestimate short term gains," "up to 2x") limit a benefit; they are not concerns by themselves. |
| G2 | [3], [8] | Preferences, rankings, and generic ratings only → Neutral. |
| G2 | [6], [23] | Inside a comparison, statements of what the tool did or cost in the work count ("this only worked because the project was tiny… coordination cost goes up fast"; "burns a ton of tokens"). |
| G3 | [27] | "Exactly what I ask… with as many shortcuts as possible" may be praise, criticism, or irony, and context is missing → Unresolved, not Mixed. |

## Appendix C: Workaround Test Applied

Test (G2): a workaround or limit counts as a concern only if the author says or clearly implies what goes wrong without it.

| ID | Workaround or cost | Does the author say or clearly imply what goes wrong without it? | Result |
|---|---|---|---|
| [5] | Overlay tool so the developer retypes AI changes | Weakly: only skimming generated code gives a poorer understanding. The deficit is stated as the tool's advantage, not as a harm. | Concern + Mitigated, Review |
| [9] | Feedback loop capped at ~5 iterations | Yes: unlimited looping would "burn through my credits." The "random walk" judgment is a separate concern. | Concern + Mitigated |
| [23] | No workaround; a stated cost | Not a workaround. The cost counts under G2 because it is stated as a cost of use ("burns a ton of tokens"). | Mixed + Trade-off, Review |
| [24] | Token-saving workflow | Only the constraint planned around ("to avoid… hitting rate limits"); the author does not treat it as a problem. | Benefit + Mitigated, Review |

Finding: the test is consistent for [9] and [23], but [5] and [24] show that nearly every workaround is described by what it avoids. The clause in G2 ("naming the constraint being planned around is not enough unless the author treats it as a problem") is needed for the test to discriminate. Whether a comparative deficit ([5]) or a usage cap ([24]) counts remains open (Open Question 1).

## Appendix D: Provisional Labels Under v1.1

These labels apply v1.1 to the discovery sample for team adjudication. They are not ground truth and should not be used as training targets. The sample was enriched for Mixed-related comments, so the distribution is not a prevalence estimate.

| ID | Label | Flag | Qualifiers | Note |
|---|---|---|---|---|
| 1 | Benefit | | Scoped | Smaller expert gain is a magnitude condition (G2). |
| 2 | Irrelevant | Review | | Vendor data practices and policies; no development link stated. |
| 3 | Neutral | | | Preference and ranking only (G2). |
| 4 | Mixed | | Reframed, Scoped | "Good approach"; bugs "probably" codified, downplayed but affirmed (G2). |
| 5 | Concern | Review | Mitigated | See Appendix C. |
| 6 | Mixed | | Scoped | The split worked on a tiny project; coordination cost grows with scope (G2). |
| 7 | Mixed | | Mitigated | "Does a decent job" on the author's features; reviews are "kind of annoying." |
| 8 | Neutral | | | Setup, generic rating, relative quality (G2). |
| 9 | Concern | | Mitigated | See Appendix C. |
| 10 | Mixed | Review | | Hedged AI link to impressive engineering; heavy runtime. |
| 11 | Mixed | | Mitigated | Tutorials and debugging "worked quite well"; a named failure needed manual work. |
| 12 | Mixed | | Scoped, Mitigated | "Works well for me"; over-engineering, managed by telling it to simplify. |
| 13 | Benefit | Review | Scoped | "LLMs fill that gap"; the review safeguard states no failure (Appendix B). Alternative: Mixed. |
| 14 | Irrelevant | Review | | Model pricing; no development link stated. |
| 15 | Mixed | | Mitigated | Some comments "pretty good," others "really hard to understand"; CLAUDE.md rules. |
| 16 | Benefit | Review | | Long-term gains forecast; overestimated short-term gains limit the benefit (G2). The case described lacks context. Whether a directional forecast with no specific effect is substantive under G2 is unclear (Open Question 8). |
| 17 | Mixed | | Scoped | "Really helpful for… filling in the gaps"; gets stuck on board setup. |
| 18 | Mixed | | Trade-off, Reframed, Mitigated | Grunt-work removal also removes learning; "same… of using Google"; recall first. |
| 19 | Mixed | | Scoped | Up to 2x for mockups; worse backend design and bad interfaces for customer work. |
| 20 | Mixed | | Mitigated | More, harder problems solved; safeguards imply drift (G2). |
| 21 | Unresolved | | | See Appendix B. |
| 22 | Mixed | Review | Reframed | See Appendix B. |
| 23 | Mixed | Review | Trade-off | Thoroughness in use vs. token cost (G2). |
| 24 | Benefit | Review | Mitigated | See Appendix C. Alternative: Mixed. |
| 25 | Concern | | Scoped | Easy reading is credited to the author's fluency (G1). |
| 26 | Mixed | | Trade-off | "Get there fast or blow up in the middle." |
| 27 | Unresolved | | | See Appendix B. |
| 28 | Benefit | | Reframed | Skill concern denied (G2). |

**Stance distribution (n = 24; Irrelevant and Unresolved excluded):** Mixed 14 (58%), Benefit 5 (21%), Concern 3 (13%), Neutral 2 (8%).
**Irrelevant (reported separately):** 2 ([2], [14]).
**Unresolved (reported separately):** 2 ([21], [27]).
**Qualifiers (multiple allowed):** Mitigated 9, Scoped 8, Reframed 4, Trade-off 3. Three comments carry more than one qualifier ([4], [12], [18]).
**Flagged for review (9):** [2], [5], [10], [13], [14], [16], [22], [23], [24].

---

## Open Questions for Team Review

| Issue | Working Assumption | Comments |
|---|---|---|
| **1. Workaround test.** Does a comparative deficit ("better understanding than skimming") or a usage cap count as "what goes wrong"? | A comparative deficit counts weakly (Review); a cap counts only if the author treats it as a problem. Please decide whether usage limits are a cost concern by default. | [5], [24] |
| **2. Implied safeguards.** When does a safeguard imply a weakness without stating it? | Counts only if the description of the safeguard states or clearly implies what it prevents (G2). Please confirm the [13] reading. | [13], [20] |
| **3. Relevance.** Do model pricing and vendor issues count without a stated development link? | No. Please confirm, and confirm that naming a coding-specific tool is enough to establish a link. | [2], [14] |
| **4. Reframing as a sign of benefit.** Does a concern recast as evidence of gains still count? | Yes, if the author still affirms the negative effect. | [22] |
| **5. Unresolved threshold.** How often should Unresolved be used? | Only when no reading is better supported. Please track its rate and inter-coder agreement in the next round; frequent use may signal the rule is too loose. | [21], [27] |
| **6. Stance proportions.** Which outcomes form the denominator? | Resolved: only the four stance categories. Irrelevant and Unresolved are excluded, consistent with the original analysis pipeline, and their counts are reported separately. | — |
| **7. Validation.** | v1.1 rules were checked only against a Mixed-enriched sample. Test on a fresh random sample before freezing. | — |
| **8. Forecasts and substantiveness.** Does a forecast that states a direction (G3) also need a specific effect to be substantive (G2)? | Provisionally, a directional forecast counts. Please decide whether G3's forecast clause is an exception to G2's specificity test. | [16] |

---

## Version history

- **v1.1:** frozen codebook tested on 8 fresh comments (round 2); the two runs agreed on all labels, qualifiers and flags.
- **v1.2:** only the Neutral definition changed, from a list of what Neutral describes to the absence of a substantive benefit or concern, with a precedence rule (a stated benefit or concern is not Neutral; unclear direction is Unresolved). All guidelines, qualifiers and appendices are unchanged. Tested on a combined run of the 8 round 2 comments and 10 comments that both original reviewers labeled Neutral.
