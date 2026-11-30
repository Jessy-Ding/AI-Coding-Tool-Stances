# Summary of Changes: Codebook v1.0 → v1.1

The structure, the five stance labels, the qualifier set, and the relevance rule are preserved. Changes target the issues raised in team feedback and the discovery runs.

## Changes by area

| Area | Issue in v1.0 | Change in v1.1 |
|---|---|---|
| **Rule set** | Guidelines contained comment-specific clauses and quotes. | G1–G6 kept with the same numbering but rewritten as general rules with invented examples. Comment-specific material moved to Appendix A (borderline cases) and Appendix B (workaround test). |
| **Comment-specific rules** | G1 "no escaping that" ([21]), G2 hedged attribution ([10]), G5 quotes from [3], [6], [8], [23]. | The resigned-language clause is removed; such cases now fall under G6. Hedged attribution stays as a general rule ("probably," "I suspect"). G5 examples are now generic. |
| **Substantive (Mixed)** | G3 (small or hedged points count) plus G4 ("requires safeguards" counts) turned most caveated positive comments into Mixed. | G3 now defines "substantive" as an affirmed, specific effect or an overall verdict on one's own work, with a two-column table of substantive vs. throwaway examples. Generic caveats, routine precautions, generic ratings, and unstated concessions do not count. Specificity, not size, decides: rare or downplayed but specific effects still count. |
| **Workarounds (G1 vs. G4)** | G1 called workarounds Neutral; G4 counted "requires safeguards" as a concern. | Merged into G4 with the proposed test: a workaround or limit counts only if the author says what goes wrong without it. A clause was added because nearly every workaround is described by what it avoids: naming the constraint planned around does not count unless the author treats it as a problem. |
| **Relevance** | Rule retained; generic praise could be read as Benefit. | Relevance rule kept verbatim, plus "naming a general-purpose model or an AI company is not enough." G5 now separates generic ratings and tool comparisons (Neutral) from statements of what a tool does or costs in the work. |
| **Unresolved** | Ambiguity was pushed into Mixed or a provisional label. | Added as a separate outcome, counted separately and excluded from stance proportions. It is used only when no reading is better supported; otherwise the best-supported label gets a Review flag. Relevance doubt still resolves to Irrelevant. |
| **G6** | "If an evaluation plainly points both ways, label it Mixed" let single ambiguous statements become Mixed. | Mixed now requires two affirmed points in opposite directions. Tone- or context-dependent cases go to Review or Unresolved, never by default to Neutral or Mixed. |
| **Magnitude claims** | Covered for scoping in G4, not for hype claims. | G4 now also says that overstated gains ("2x, not 10x") are not a concern unless a negative effect is affirmed. |
| **Qualifiers** | "At most one" required a subjective choice of the "most representative" qualifier. | Each qualifier is coded independently; all that clearly apply are assigned. Allowed labels are stated per qualifier, and none are given to Irrelevant or Unresolved. This removes the tie-breaking judgment at little cost; the "clearly met" bar guards against inflation. |
| **Quoted text (G1)** | Text in quotation marks was ignored even when it was the author's own. | Only opinions attributed to others are excluded. Terms, scare quotes, examples, and the author's own phrasing stay. Explicit endorsement ("I agree") adopts a view. |
| **Attribution (G2)** | Effects credited to "the setup" were excluded, which could drop real GenAI benefits. | An effect is excluded only when the author explicitly credits something other than GenAI. A workflow, prompt, setup, or oversight does not rule out a GenAI contribution. |
| **Review flag** | Used for both hard cases and undecidable ones. | Now only for an assigned label whose reading is better supported but contestable. |

## Workaround test results ([5], [9], [23], [24])

| ID | v1.0 | v1.1 | Reason |
|---|---|---|---|
| [5] | Neutral, Mitigated | Concern, Mitigated, Review | The author implies skimming generated code gives weaker understanding, stated only comparatively. |
| [9] | Concern, Mitigated | Concern, Mitigated | The cap is explained by credit cost; consistent. |
| [23] | Mixed, Trade-off, Review | Mixed, Trade-off, Review | A stated cost, not a workaround; consistent under G5. |
| [24] | Neutral, Mitigated | Benefit, Mitigated, Review | Rate limits are only the constraint planned around; the output is no longer excluded as "credited to the setup" (G2). |

## Other provisional labels that changed

| ID | v1.0 | v1.1 | Driver |
|---|---|---|---|
| [13] | Mixed | Benefit, Review | The review safeguard states no failure (G4). |
| [16] | Mixed, Review | Benefit, Review | Overestimated short-term gains limit a benefit; not a concern (G4). |
| [21] | Concern, Review | Unresolved | Resigned-language clause removed; tone is undecidable (G6). |
| [27] | Mixed, Review | Unresolved | A single ambiguous statement is not Mixed (G6). |
| [4] | Mixed, Review, Reframed | Mixed, Reframed, Scoped | The revised G3 settles the downplayed concern; multiple qualifiers allowed. |

Several other comments gained a second qualifier ([12], [18]). Distribution under v1.1: Mixed 14, Benefit 5, Concern 3, Neutral 2, Irrelevant 2, plus 2 Unresolved. These labels were derived by applying the rules, not by tuning the rules to them, and the sample remains Mixed-enriched.

## Flagged, not resolved

Left as open questions rather than fixed with narrow exceptions: whether comparative deficits and usage caps count under the workaround test ([5], [24]); when a safeguard implies a weakness ([13]); whether naming a coding-specific tool establishes relevance; whether a concern recast as a sign of benefit still counts ([22]); the Unresolved threshold; whether Irrelevant is excluded from stance proportions; and the need to validate v1.1 on a fresh random sample.
