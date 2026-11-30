# Candidate Stance Codebook: Developer Stances Toward Generative AI in Software Development

Give each comment exactly **one** primary label for the commenter's own evaluation of generative AI (GenAI) in software development work. Judge only the text shown.

## Labels

| Label | Definition |
|---|---|
| **Benefit** | A positive judgment of GenAI for development work (productivity, speed, quality, capability), with no substantive concern. |
| **Concern** | A negative judgment or risk of GenAI for development work (code quality, review burden, skill loss, jobs, security, cost, lock-in), with no substantive benefit. |
| **Mixed** | Both a substantive benefit and a substantive concern. |
| **Neutral** | Relevant to development work, but only describes tools, setups, workflows, differences, preferences, or facts, with no evaluation of GenAI's impact. |
| **Irrelevant** | Not about using GenAI in development work: not about coding, developer tools and workflows, developer jobs and skills, or the cost of running models for that work. If the text does not establish a link to development work, do not infer one. |

## Guidelines

**G1. Use only the commenter's own words and stated evaluations.**
- Ignore quoted text from others, whether marked with ">" or with quotation marks.
- Count a judgment only if the wording states it or clearly implies it.
- A workflow, workaround, safeguard, or constraint is Neutral unless the author evaluates it.
- Resigned language about an unavoidable AI-related burden ("there is no escaping that") counts as an implied concern.

**G2. Count only effects the author links to GenAI.**
- The link counts even when it is hedged ("I can only imagine that that itself is a product of AI").
- Effects credited to tests, the author's skill, or the setup do not count.

**G3. A concern counts if the author affirms a negative effect.**
- Small, rare, avoidable, or hedged points count, and so do concessions ("X is great, but…").
- A concern still counts when the author explains it, downplays it, or says it is not unique to AI.
- A concern does not count when the author denies the negative effect, or only reports others' worries without affirming them.

**G4. Conditions count only when they name a weakness or a harm.**
- "It requires safeguards," "it overengineers," and "it gets stuck" are concerns, even when the author manages them.
- A condition is not a judgment when it only says where a benefit is bigger or smaller, or where a concern does not apply.

**G5. Distinguish tool comparisons from evaluations of GenAI's impact.**
- A comparison between AI tools is Neutral when it only describes relative performance, quality, usability, or preferences, including relative code quality ("better," "not on par," "80% thorough").
- Generic praise or criticism of a tool without a stated effect ("pretty good," "a very good alternative") is also Neutral.
- A judgment counts when the author clearly describes a benefit, limitation, or cost of using GenAI for development work ("looks into… more of the codebase," "burns a ton of tokens," "it got stuck," "worked quite well").
- Do not infer a Benefit or Concern solely from one AI tool being better or worse than another.

**G6. Forecasts and unclear statements need a direction.**
- A forecast counts if it states a direction for development work.
- Mixed still requires both a substantive benefit and a substantive concern. A contrast between expectations is not Mixed by itself.
- If an evaluation plainly points both ways, label it Mixed.
- If the direction depends on tone, intent, or missing context, choose the best-supported label and add a **Review** flag. Do not default to Neutral.

## Optional Qualifier

A qualifier describes how a stance is expressed. It does not change the primary label.

Give each comment **at most one** qualifier, or none. If several apply, choose the single most representative one: the one that best explains how the author arrives at their stance.

| Qualifier | Meaning | Examples |
|---|---|---|
| **Scoped** | The judgment applies only to certain users, tasks, projects, or settings. | [1], [12], [25] |
| **Mitigated** | The author proposes or uses an approach to manage an AI-related weakness. This does not by itself imply a negative stance (G1). | [5], [7], [15], [24] |
| **Reframed** | The author recasts a concern as minor, normal, not specific to AI, or a sign of benefit. Can occur with Mixed or Benefit (G3). | [4], [22], [28] |
| **Trade-off** | One source yields both a benefit and a cost, for GenAI in general or for a specific tool. Use only with Mixed. | [18], [23], [26] |

---

## Appendix: Reference Labels

Comments with a **Review** flag have provisional labels for team adjudication.

| ID | Label | Flag | Qualifier | Justification |
|---|---|---|---|---|
| 1 | Benefit | | Scoped | "Bridge those gaps." A smaller gain for experts is not a concern (G4). |
| 2 | Irrelevant | Review | | No development use is stated. The comment is mainly about vendor data practices, ethics, and policies, which is AI company business (G1). |
| 3 | Neutral | | | Only a preference and a relative comparison: "I stuck with Claude Code," "ergonomics are better," "a very good alternative, well above Codex" (G5). |
| 4 | Mixed | Review | Reframed | The approach is "good." Saying it "probably did" codify bugs affirms a negative effect; "already there anyways" only downplays it (G3). |
| 5 | Neutral | | Mitigated | Proposes a tool to keep developers engaged with generated code. The proposal states no negative judgment of AI (G1). |
| 6 | Mixed | | Scoped | "This only worked because the project was tiny" implies the split workflow worked, and "coordination cost goes up fast" is a cost (G4, G5). "Much better at UI structure" is relative and does not count on its own. |
| 7 | Mixed | | Mitigated | "It does a decent job." Reviewing AI worktrees is "kind of annoying." |
| 8 | Neutral | | | A setup description, generic praise ("pretty good"), and relative quality ("not on par with gpt5-codex and Claude") (G5). |
| 9 | Concern | | Mitigated | Easy checking is credited to unit tests (G2). Agent loops are "a more-sophisticated random walk." |
| 10 | Mixed | Review | | The author links the impressive engineering to AI ("I can only imagine… a product of AI") (G2). The runtime is "so resource heavy." |
| 11 | Mixed | | Mitigated | "Worked quite well." "Opus got bogged down… I stepped in" (G3). |
| 12 | Mixed | | Scoped | "It works well for me" in this project setting. "The main challenge is to avoid over engineering" (G4). |
| 13 | Mixed | | Scoped | "LLMs fill that gap." The author is still called in "to shoot down" integration attempts made without review. |
| 14 | Irrelevant | Review | | No development use is stated, and "they" is unknown (G1). If judged relevant, the price advantage is relative (G5), and "chatty… Only downside" is a limitation. |
| 15 | Mixed | | Mitigated | Some comments are "pretty good." Others are "really hard to understand." |
| 16 | Mixed | Review | | Provisional. "Underestimate long term gains" is a benefit. Whether "overestimate short term gains" is a substantive concern is unclear (G6). |
| 17 | Mixed | | Scoped | "Really helpful for… filling in the gaps." "Sometimes even Claude gets stuck." |
| 18 | Mixed | | Trade-off | "Excellent for removing a lot of grunt work." "Something can still be lost" (G3). |
| 19 | Mixed | | Scoped | A mockup is "probably fine," but the author warns of "bad interfaces and slowing down development" (G3, G4). |
| 20 | Mixed | | Mitigated | "Solve more problems." "Requires safeguards… reign it in" (G4). |
| 21 | Concern | Review | | The quoted complaint is excluded. The author's own "you will be reviewing AI PRs, there is no escaping that" implies an unavoidable burden (G1). |
| 22 | Mixed | Review | Reframed | "Struggles to keep up" is affirmed but recast as something large teams also face (G3). Benefit: "efficiency gains." |
| 23 | Mixed | Review | Trade-off | The model's thoroughness ("looks into more sources, more of the codebase," "go the extra mile") is a benefit in use, and "burns a ton of tokens" is a cost (G5). "Sonnet is 80% thorough" is relative and does not count on its own. |
| 24 | Neutral | | Mitigated | A rate-limit workaround. The outcome is credited to the setup (G1, G2). |
| 25 | Concern | | Scoped | "Difficult to improve yourself and also manage the quality." "I can instantly read llm code" only marks where the concern does not apply (G4). |
| 26 | Mixed | | Trade-off | "Get there fast or blow up in the middle." |
| 27 | Mixed | Review | | "Exactly what I ask" versus "as many shortcuts as possible." Tone and intent are uncertain (G6). |
| 28 | Benefit | | Reframed | The concern is denied: "I also don't see a fundamental difference" (G3). Benefit: "higher level of abstraction." |

**Distribution:** Mixed 17, Neutral 4, Concern 3, Benefit 2, Irrelevant 2 (total 28).

**Qualifiers:** Mitigated 8, Scoped 7, Reframed 3, Trade-off 3, none 7.

**Flagged for review (9):** [2], [4], [10], [14], [16], [21], [22], [23], [27].

---

## Open Questions for Team Review

These are preliminary working assumptions, not final decisions. Please review them and suggest changes.

| Issue | Working Assumption | Comments |
|---|---|---|
| **1. Tool comparisons.** When does comparing AI tools express a stance? | Relative comparisons, preferences, and generic praise are Neutral ([3], [8]). A description of what a tool actually does in the work, or what it costs, counts even inside a comparison ([6], [23]). [23] leans Mixed + Trade-off: Opus's thoroughness is a benefit and its token use is a cost. Please confirm that thoroughness counts as a benefit and not only as a comparison with Sonnet. | [3], [6], [8], [23] |
| **2. Relevance.** Do model pricing and vendor issues count without a stated link to development work? | No. [2] (vendor data practices and policies) and [14] (model pricing) establish no development context, so both are Irrelevant. Please confirm that relevance should not be inferred from the discussion context. | [2], [14] |
| **3. Reframing.** When does a reframed concern still count? | It counts if the author still affirms a negative effect, even when they say it is not unique to AI ([4], [22] → Mixed). It does not count if the author denies the effect. [28] leans Benefit + Reframed, because "I also don't see a fundamental difference" is a denial, not only a reframing. Please confirm this distinction. | [4], [20], [22], [28] |
| **4. Forecasts.** Does saying short-term gains are overestimated count as a concern? | Lean Mixed for [16], because the author contrasts overestimated short-term gains with underestimated long-term gains. This is not a general rule: Mixed still requires a substantive benefit and a substantive concern. | [16] |
| **5. Hedged AI attribution.** Does a hedged belief that something is AI-made count as an evaluation of GenAI? | Yes. "I can only imagine… a product of AI" expresses the author's view, so [10] is Mixed. | [10] |
| **6. Resigned inevitability.** Does "there is no escaping that" imply a concern? | Yes. It implies an unwanted but unavoidable burden, so [21] is Concern. This is the most interpretive assumption in G1. | [21] |
| **7. Unclear tone.** How should an evaluative but ambiguous statement be labeled? | No firm assumption yet. [27] is provisionally Mixed because its plain wording points both ways, but the author's intent is uncertain. | [27] |