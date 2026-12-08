# Developer Concerns and Expectations toward Generative AI

Practical NLP final project. We analyze 1,014 public Hacker News comments about generative AI in software development: what topics developers discuss, and which topics lean towards **Concern** or **Benefit**.

The [proposal](docs/Project_Proposal.docx), [main v2 report](summary_report_v2.md), and [v1 sensitivity report](REPORT.md) describe the project and its limitations. The [October review](docs/REVIEW_2026-10-24.md) is historical. Supplementary analyses are in `appendix/` and `results/topic_refinement/`.

**Topic analysis:** original BERTopic assignments with finalized names are the main analysis. The [26-comment regrouping](results/topic_refinement/README.md) is a supplementary comparison; automatic Unassigned reassignment is an unvalidated appendix experiment. Topic 12 is **Personal projects and development experiences** in the main analysis (26 comments), and **Personal projects and applications** only in `review26` (12 comments).

The pipeline is four main notebooks that share one helper module (01 to 04), plus four notebooks for the label refinement and the human checks: 02b (development and test comments for the codebook), 02c (relabel everything with the frozen codebook), 05 (human audit of the labels) and 06 (human check of the topic names). Labels come from two blind LLM reviewers, so most of the work is topic modeling, label agreement, and checking that off-the-shelf sentiment tools can or cannot recover those labels.

There are two label versions. **v1** is the original reviewer labels (notebook 02, original instructions, files without a suffix). **v2** is the same comments relabeled with the frozen codebook v1.2 (notebook 02c, files ending in `_v2`). The paper uses v2 as the main result and v1 as a sensitivity analysis.

## Project layout

```
data/
  comments.csv              the dataset: doc_id, thread_group, text (read-only, never written to)
  dataset_info.json         how the data was sampled, with a checksum
src/
  utils.py                  shared helpers (loading, batching, label parsing, statistics, topic metrics)
codebook/
  codebook_v1.1_frozen.md   frozen codebook v1.1 (tested on 8 fresh comments)
  codebook_v1.2_frozen.md   frozen codebook v1.2 (only the Neutral definition changed); used for the v2 labels
  known_ambiguities.md      ambiguities found when testing the codebooks, and how they are handled
01_embed_topics.ipynb       embeddings, LDA vs. BERTopic, topic tables
02_labels.ipynb             v1 labels: reviewer batches, merge, agreement (original instructions)
02b_mixed_discovery_sampling.ipynb   development and test comments for the codebook, prompt builders, run comparisons
02c_relabel_v2.ipynb        v2 labels: relabel all comments with the frozen codebook, merge, compare with v1
03_sentiment_baselines.ipynb  VADER, GoEmotions, supervised baseline vs. the reviewer labels
04_stance_by_topic.ipynb    main result: stance by topic
05_human_audit.ipynb        stratified human audit of the v2 labels
06_topic_name_check.ipynb   human check of the BERTopic names: reviewer sheets, tally, final names
results/                    every output the notebooks produce (created automatically)
requirements.txt
README.md
```

Rule: the dataset lives in `data/` and nothing writes there. Everything generated goes to `results/`. The codebooks are written by hand and never edited by notebooks; a change means a new version with a new file name.

## Dataset

- **Source:** Hacker News comments collected through the public Algolia HN Search API. We manually selected two discussion-rich threads per query (12 total) from threads with at least 30 comments. The search window was 2025-10-09 inclusive to 2026-10-09 exclusive, America/Los_Angeles.
- **Search terms:** AI coding, coding assistant, AI programmer, LLM code, vibe coding, Copilot.
- **Collection:** Up to the newest 100 candidates per selected thread yielded 1,108 comments. After initial text cleanup, the collector removed 94 comments with fewer than 10 words, leaving 1,014. Empty-text and duplicate-text filters each removed zero comments. The final privacy pass retained all 1,014 rows.
- **Collection record:** [Data collection](docs/DATA_COLLECTION.md) documents the selection, cleaning, filter counts, and dataset checksum, checked against the original local records.
- **Fields:** `doc_id` (random key), `thread_group` (random thread key), `text` (cleaned; case, punctuation and negation kept).
- **Privacy:** pseudonymized public text, not guaranteed anonymous. Author names are not in the file. Check course rules before sharing it publicly.
- Quoted text from parent comments is kept inline (about 11% of comments start with `>`), and removed links and code appear as `[URL]` and `[CODE_BLOCK]`.

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m ipykernel install --user --name hn-project
jupyter lab                          # pick the "hn-project" kernel
```

- Python 3.12 is recommended. If `hdbscan` fails to build on a newer Python, switch to 3.12.
- `requirements.txt` uses lower bounds, not exact versions. After a successful install, run `pip freeze > requirements-lock.txt` and share it so everyone has identical packages.
- `gensim` is optional (only for the C_v coherence cell in notebook 01).
- First runs download models: MiniLM (notebook 01) and the GoEmotions RoBERTa model (notebook 03, a few hundred MB).

Start every notebook from the project root so `data/` and `results/` resolve correctly.

## Run order

```
01_embed_topics ──┐
                  ├──> 03_sentiment_baselines   (needs 01 embeddings + labels)
labels ───────────┤
                  └──> 04_stance_by_topic       (needs 01 topics + labels + topic_names.csv)

02_labels (v1) ──> 02b (development and test comments) ──> codebook v1.2 frozen
02_labels (v1) ──> 02c_relabel_v2 (uses v1's comment order) ──> labels_all_v2.csv ──> 03, 04 and 05

01 ──> topic_names_draft.csv ──> topic_names.csv (draft names) ──> 06_topic_name_check ──> topic_names.csv (final names) ──> 04
                                  06 also reads labels_all_v2.csv, only to find the usable comments
```

"labels" is `labels_all.csv` (v1) or `labels_all_v2.csv` (v2). Notebooks 03 and 04 have two settings in their config cell: `LABELS_FILE` (default `labels_all_v2.csv`) and `OUT_SUFFIX` (default `_v2`, which keeps the v1 outputs untouched). Set them to `labels_all.csv` and `""` to reproduce the v1 results.

Notebooks 01 and 02 do not depend on each other, so two people can work on them in parallel. Notebook 04 does not need 03. Notebooks 02b, 02c, 05 and 06 only read files that earlier notebooks wrote; they never edit them (06's last cell is the one exception: it rewrites `topic_names.csv` and keeps `topic_names_original.csv`). 02b, 05 and 06 refuse to redraw a round or sample that is already saved, so do not use "Run All" on them after that. In 06, `FORCE = True` redraws and is only safe before anyone has seen the sheets. 02c rewrites its batch files but never touches the reply files; the cells after the manual labeling step need `results/replies_v2/` to be filled first.

Notebooks 01–03 validate cache provenance using metadata sidecars; an absent or incompatible sidecar requires regeneration or explicit audit, not automatic reuse. Notebooks 03 and 04 save version-suffixed provenance/configuration for the selected labels. Previously saved results predate these checks and should be regenerated before treating them as outputs of the merged notebooks.

### Manual steps (not automated)

1. **v1 reviewer labeling (notebook 02, done).**
   - Run the notebook up to the batch cell. It writes `results/label_batches/batch_*.txt` (about 21 files of 50 comments).
   - Open **two separate fresh chats**, one per reviewer, on the same model and settings. Paste each batch in turn, with no extra comments.
   - Paste the replies, in order, into `results/replies/reply_a.txt` and `reply_b.txt`.
   - Edit the `REVIEWERS` dictionary in the config cell so the exact model and settings are recorded.
   - Run the rest. If a reviewer skipped comments, the notebook writes small re-send batches in `results/label_batches_redo/`; append those replies to the same reply file.
   - Never run with `FORCE_REGENERATE = True` after labeling has started; it renumbers the comments.
2. **Name the topics (after notebook 01).** Copy `results/topic_names_draft.csv` to `results/topic_names.csv` and fill in the `name` column, following the [topic naming guidelines](#topic-naming-guidelines) below. Keep the `size` and `top_words` columns: notebook 04 uses `size` to warn if the names file is out of date.
3. **Codebook development (notebook 02b, done).** See [Label refinement](#label-refinement-codebook-and-v2-labels).
4. **v2 relabel (notebook 02c).**
   - Run the config and batch cells. It writes `results/label_batches_v2/batch_*.txt` (21 files of 50 comments); each file holds the full prompt: instructions, the codebook rules and examples up to Appendix A, the reply format, and the comments with their original numbers.
   - Open **two separate fresh chats**, one per reviewer, on the same model and settings, and paste each batch in turn. Edit the `REVIEWERS` dictionary so the exact model and settings are recorded.
   - Paste the replies, unedited and in order, into `results/replies_v2/reply_a.txt` and `reply_b.txt`. Keep a short run log (date, model, settings, manual edits: none).
   - Run the rest. Skipped comments produce re-send batches in `results/label_batches_v2_redo/`; append those replies to the same reply file and run the cell again.
5. **Human audit (notebook 05).** It draws about 40 comments stratified by v2 label (hard cases oversampled, development comments excluded), writes one blank sheet per labeler (text only), and later compares the filled sheets with each other and with the LLM reviewers. Each labeler saves their sheet in `results/human_audit/filled/` and does not share it until all labelers have finished. The random-draw spot check at the end of notebook 02 (`human_spot_check.csv`) is superseded by this notebook.

6. **Topic-name check (notebook 06, done).**
   - Run it after notebook 02c, with the draft names in `results/topic_names.csv`. Set the reviewers' names in `PRIMARY` and `SECOND` (they become the sheet file names).
   - For each of the 14 topics the primary reviewer gets 8 comments: 2 representatives, 3 random from the v2 usable comments, and 3 random from the whole topic. Unassigned is skimmed only, with 4 usable and 4 other random comments and no name. Four key topics (General AI, Code quality, Agents, Pricing) get a second reader with 5 further comments, 3 of them usable. Sheets (`results/topic_check/sheets/`) show text only; no stance label is ever shown, and comments are shuffled so the sheets do not reveal how each was drawn.
   - Each reviewer rates every comment as fits, partly or does not fit, and gives a verdict and a proposed name per topic. Save the finished sheets in `results/topic_check/filled/`.
   - Run the tally cell. It writes `topic_check_summary.csv` and the template `topic_names_decisions.csv`; discuss the flagged topics as a team, fill `final_name` for every topic, then run the apply cell. It checks length (2 to 6 words), uniqueness and stance words, and writes the final `topic_names.csv`.
   - Then rerun notebook 04 for both label versions (notebooks 01 and 03 do not need to be rerun).
   - Reading the tally: `yes_share_drawn_usable` and `yes_share_other_draws` compare **sampling sources** (usable-pool draws versus representatives plus random draws from the whole topic), not usable versus non-usable comments, and each is based on a handful of comments. The name check is a human check by three team members, not an independent validation.

If you re-run notebook 01 with different settings, topic ids change. Redo the naming step (and the topic-name check) before running notebook 04.

## Label refinement (codebook and v2 labels)

**Why:** the feedback asked us to define "Mixed" clearly, and the baselines are scored against LLM labels, so the labels needed a clear definition and a human check. We let the data suggest the rules (HICode-inspired, not a full HICode implementation): an LLM described comments openly, the team consolidated the patterns into a codebook, tested it on fresh comments, froze it, and relabeled everything.

**What happened, in order**

1. **Development set (02b, round 1).** 28 comments: 16 labeled Mixed by either reviewer, 4 Mixed-related reviewer disagreements, and 8 controls with an agreed Concern, Benefit or Neutral label. The number 28 is a project choice, not a statistical one. Draws are spread across the 12 threads, the groups never overlap, and each round has a saved seed (`BASE_SEED + ROUND`).
2. **Discovery.** Two separate fresh chats described each comment's benefits and concerns without any categories (the discovery prompt, `B v2`, is recorded in `round1_config.json`). The team consolidated the two outputs into a candidate codebook and froze **v1.1**: the five original labels plus Unresolved, general guidelines (G1 to G6), and optional qualifiers (Scoped, Mitigated, Reframed, Trade-off).
3. **Test on 8 fresh comments (02b, round 2).** Two blind runs applied v1.1: they agreed on every label, qualifier and flag, 0 of 2 controls came out Mixed, and four comments were flagged Review. They are recorded in `codebook/known_ambiguities.md`.
4. **v1.2.** The Neutral definition was too narrow (it listed what Neutral describes, not the absence of a judgment), so it was rewritten. Nothing else changed. A combined run (8 round 2 comments plus 10 comments both original reviewers labeled Neutral) was compared with v1.1; the team kept v1.2 as final. The ambiguities this left are in `codebook/known_ambiguities.md`.
5. **Relabel (02c).** All 1,014 comments were labeled by two blind reviewers with the frozen v1.2 prompt (the same prompt that was tested), saved as `labels_all_v2.csv`. Unresolved comments are kept but never count as usable for stance (`agreed_rel` requires the same Benefit, Concern, Mixed or Neutral label from both reviewers).
6. **Analysis on both label versions** (03 and 04), then the **human audit** (05).

**What changed between v1 and v2.** The v1-to-v2 transition table (`label_transitions_v1_v2.csv`) and the sensitivity tables (`label_sensitivity_v2*.csv`) show it. The largest effect is relevance: the codebook adds "do not infer a link to development work", and comments both v1 reviewers called relevant were reclassified as agreed Irrelevant (`relevance_shift_v1_v2.csv` lists them). The human audit's `relevance_shift` stratum checks which version is right.

**Keep out of git:** `results/mixed_dev/dev_ids_private.csv`, `results/mixed_dev/round*_controls_check.csv`, `results/human_audit/audit_sample_private.csv` and `results/human_audit/audit_discrepancies_private.csv` contain the original labels, roles or LLM labels, so people doing discovery or labeling must not see them. List them in `.gitignore`. `dev_ids_private.csv` is also the exclusion list for the audit, so keep a copy outside the repo. Never run 02b with `FORCE = True` after someone has used that round.

## Topic naming guidelines

Topic models return word lists and clusters, not names, so the names in `results/topic_names.csv` are our interpretation.

**Process**

1. Open the topic table `results/topics_bertopic_mcs*.csv` from notebook 01. Each topic has its top words, size, two representative comments, and thread concentration. The representatives are the comments closest to the topic's center, so they show what the topic is mostly about.
2. Read more than two comments per topic: about 10, including some from the edges. Filter `topic_assignments.csv` joined to `comments.csv` to pull them. A topic can look clean from its top words and turn out to be a mix.
3. Write a short descriptive name, about 2 to 6 words, that says what people are talking about (for example "Local models and hardware" or "Pricing and usage limits").

**Rules**

- Do not put stance in the name. Avoid names like "Developer fears about code quality", because stance is what notebook 04 measures.
- Do not name topic -1. The notebook labels it "Unassigned" automatically.
- Be honest about messy topics. If a topic has no coherent theme, call it "General discussion" or "Mixed" instead of forcing a category.
- Check the `dominant_share` column. If a topic comes mostly from one thread, name it for what it covers (for example the specific tool or story) and note that it reflects that thread.

**How the names for this project were made** (fill in before submitting)

- Names were drafted with an LLM: Claude Sonnet 5.5, medium effort, Oct 24, 2026.
- It was given: top words, size and example comments per topic, and the guidelines above.
- Names were then checked against the comments (notebook 06) by three team members, who each read about 8 comments per topic (from the whole topic and from the v2 usable comments), with a second reader for four key topics. 8 of the 14 names were changed: Topic 1 (Code quality, understanding and productivity), 2 (AI agents and code comments), 3 (Personal coding model setups and usage), 5 (Vibe coding and engineering practices), 6 (Programming learning and work), 10 (Company and consumer behavior), 11 (Testing and AI agent workflows) and 12 (Personal projects and development experiences, previously Miscellaneous). The check is by the team, not an independent validation.
- Do not paste the LLM output without reading the comments yourself; the names are only as good as that check.

## What each notebook produces (all in `results/`)

| Notebook | Main outputs |
|---|---|
| 01 | `embeddings_minilm.npy`, `embedding_ids.csv`, `topic_assignments.csv`, `topic_model_comparison.csv`, `topics_lda_K*.csv`, `topics_bertopic_mcs*.csv`, `topic_names_draft.csv`, `topic_run_config.json` |
| 02 (v1) | `label_instructions.txt`, `label_input.csv`, `label_batches/`, `labels_all.csv`, `label_disagreements.csv`, `labels_summary.json` |
| 02b | `mixed_dev/`: `round<R>_config.json`, `round<R>_discovery_input.csv`, `round<R>_codebook_label_input.txt` and config, the raw runs in `round2_runs/` and `validation_v1_2_runs/`, `round2_run_comparison.csv`, `validation_v1_2_*` files; not committed: `dev_ids_private.csv`, `round<R>_controls_check.csv` |
| 02c (v2) | `label_batches_v2/` and `label_batches_v2_config.json`, `replies_v2/` (raw replies), `labels_all_v2.csv`, `label_disagreements_v2.csv`, `labels_summary_v2.json`, `label_transitions_v1_v2.csv`, `label_sensitivity_v2.csv` |
| 03 | `sentiment_scores_all.csv`, `sentiment_predictions.csv`, `sentiment_metrics.csv`, `sentiment_config.json`, `paired_method_comparisons.csv` (v1) and the same names ending `_v2` (v2); `goemotions_scores.csv` (cache, label-independent). **`paired_method_comparisons_v2.csv` comes from `utils.paired_method_comparisons` (8 rows, seed 20261024, 2,000 whole-thread resamples) on `sentiment_predictions_v2.csv`. The main results cell of notebook 03 writes it when `OUT_SUFFIX = "_v2"`; the last "recompute from saved predictions" cell writes only the v1 file `paired_method_comparisons.csv`.** |
| 04 | `stance_by_topic.csv`, `stance_by_thread.csv`, `stance_overall.csv`, `forest_stance_by_topic.png` (v1) and the same names ending `_v2` (v2) |
| 05 | `human_audit/`: `audit_strata.csv`, `audit_config.json`, `sheets/`, `filled/`, `audit_adjudication.csv`, `audit_summary.json`; not committed until the audit is complete: `audit_sample_private.csv`, `audit_discrepancies_private.csv` |
| 06 | `topic_check/`: `sample_key.csv` (how each comment was drawn), `topic_check_summary.csv` (tally), `topic_names_decisions.csv` (final decisions); apply cell writes `topic_names.csv` and preserves `topic_names_original.csv`. Review sampling is complete; do not redraw it. Each topic's 8 primary comments are 2 representatives, 3 random from the v2 usable comments (`random_usable`) and 3 random from the whole topic (`random_all`). Only the `random_usable` draws are guaranteed usable, so `yes_share_drawn_usable` versus `yes_share_other_draws` compares sampling sources, not usable versus non-usable comments. |
| `scripts/refine_topics.py` | `topic_refinement/`: original vs. `review26` vs. automatic-candidate comparisons for both label versions, with settings and hashes. Run after notebook 04 for v1 and v2. |

The extra analysis files `relevance_shift_v1_v2.csv` and `label_sensitivity_v2_flagboth.csv` come from small cells at the end of 02c.

## Where to find the numbers for the paper

| Claim | File |
|---|---|
| v1 reviewer agreement, kappa, usable comments | `labels_summary.json` |
| v2 reviewer agreement, kappa, usable comments, Unresolved and Review-flag counts | `labels_summary_v2.json` |
| v1 to v2 label changes (including the relevance shift) | `label_transitions_v1_v2.csv`, `relevance_shift_v1_v2.csv` |
| Stance counts with and without Review-flagged comments | `label_sensitivity_v2.csv`, `label_sensitivity_v2_flagboth.csv` |
| Codebook test results and known ambiguities | `codebook/known_ambiguities.md`, `mixed_dev/round2_run_comparison.csv`, `mixed_dev/validation_v1_2_run_comparison.csv` |
| Size, seed and pool sizes of each development round; prompt hashes | `mixed_dev/round<R>_config.json`, `mixed_dev/*_label_config.json` |
| Human audit: strata, sampling fractions, agreement, weighted estimate | `human_audit/audit_strata.csv`, `human_audit/audit_summary.json` |
| BERTopic vs. LDA (coherence, diversity, stability, outliers) | `topic_model_comparison.csv` |
| Topic-name check tallies, second reads, final name decisions | `topic_check/topic_check_summary.csv`, `topic_check/topic_names_decisions.csv`, `topic_names.csv` |
| Qualifier counts and reviewer overlap | `labels_all_v2.csv` (`qualifiers_a`, `qualifiers_b`) |
| Thread-level paired comparison of the baselines | `paired_method_comparisons.csv` (v1); `paired_method_comparisons_v2.csv` (v2) |
| Topic list with sizes, words, thread concentration | `topics_bertopic_mcs*.csv` |
| Off-the-shelf tools vs. reviewer labels | `sentiment_metrics_v2.csv` (v2), `sentiment_metrics.csv` (v1) |
| Overall class shares | `stance_overall_v2.csv`, `stance_overall.csv` |
| Concern vs. Benefit by topic, with intervals | `stance_by_topic_v2.csv`, `forest_stance_by_topic_v2.png` (and the v1 files) |
| Targeted regrouping sensitivity and automatic-candidate experiment | `topic_refinement/stance_comparison.csv`, `topic_refinement/README.md` |
| Differences between threads | `stance_by_thread_v2.csv`, `stance_by_thread.csv` |

## Key design decisions

- **Every comment is labeled.** There is no relevance classifier, sampling, or weighting in the label pipeline. The reviewers' Irrelevant label does the relevance filtering, and shares are plain counts.
- **Stance shares use agreed-relevant comments only:** both reviewers gave the same Benefit, Concern, Mixed or Neutral label. Disagreements, Irrelevant and Unresolved comments are excluded from the shares but counted separately.
- **The codebook is frozen before it is evaluated.** v1.1 and v1.2 are tagged files; the Review flag marks borderline comments and never changes a label. Comments flagged Review keep their label, and the sensitivity tables show the shares without them.
- **Relevance is judged from the comment text alone.** The codebook says not to infer a link to development work, so context-dependent replies can be Irrelevant. This is a deliberate choice with a measurable cost (see the relevance shift), reported alongside the v1 results.
- **No fixed train/test split.** The off-the-shelf tools are not trained on our data, so every labeled comment is a test comment. The supervised baseline uses thread-grouped cross-validation, so comments from one thread never appear in both training and testing.
- **Settings are fixed in advance** (VADER ±0.05, GoEmotions threshold 0.3). The sensitivity tables are descriptive; do not use them to pick a winner.
- **Two kinds of uncertainty.** Comment-level intervals treat comments as independent. Thread-level intervals resample whole threads and are the more honest ones. A topic is called thread-robust only if both exclude zero.
- **Development comments are kept out of the audit.** Comments used to build or test the codebook are listed in `dev_ids_private.csv` and excluded from the human audit, so the rules are not checked on the comments that suggested them.
- **The human audit oversamples hard cases.** Strata, sampling fractions (n/N, column `sampling_prob`) and weights (N/n) are recorded. Report per-stratum results and the weighted estimate; the unweighted pooled number is not corpus accuracy.
- **The topic-name check compares sampling sources.** Reviewers read comments from the whole topic and from the v2 usable comments. The usable-pool draws are the only ones filtered for usability, so a difference in fit between the two sources is not a usable versus non-usable difference, and it is weak evidence with 3 and 5 comments per topic.
- **Thread baseline.** Notebook 04 shows what a topic's lean would be if its comments leaned like the rest of their own threads, to separate topic effects from thread effects.
- **Original clustering is the main topic analysis.** Renaming changes descriptions, not assignments. The 26-comment manual regrouping is supplementary because only one cluster received a complete manual reassignment. Unassigned is not counted as a discovered topic.

## Limitations to state in the paper

- All labels come from LLM reviewers of the same model family. Agreement shows consistency, not correctness. The human audit is only about 40 comments, and the labelers wrote the codebook, so they are not fully independent of it.
- The strict relevance rule moved about 108 comments that both v1 reviewers called relevant to Irrelevant, shrinking the usable set from 534 to 401. Concern lost more than Benefit, so the overall lean and the topic-level results depend on this rule; report v1 and v2.
- Reviewer A is more inclusive on relevance than reviewer B, and Neutral vs. Irrelevant is the largest source of disagreement.
- Review was used on about 47% of comments by at least one reviewer (about 31% by both), so it is a weak signal of which comments are truly borderline.
- v1.2 treats general but meaningful benefits or concerns as substantive, which made Mixed about twice as common as in v1. That reading was accepted for time reasons (`codebook/known_ambiguities.md`).
- The codebook was built from 28 development comments and tested on 8 and 18 more, with two runs of the same model each time. Qualifiers (Scoped, Mitigated, Reframed, Trade-off) appear on 190 of the 401 usable comments (47%), mostly on Mixed (91%) and rarely on Neutral (16%); the two reviewers overlap on 59% to 81% of each qualifier's assignments, so they may not separate comments well.
- Model identities and effort settings (Claude Sonnet 5.5, medium effort; Opus 5.5 for the codebook tests) come from the team's own records, not from an independent log.
- BERTopic's selected `min_cluster_size` (25) is the largest value in the grid, the topic count varies by seed (11.8 on average, 14 for the seed used), and all stance-by-topic results use the seed-42 assignments.
- The data is 12 hand-picked threads, so results do not generalize to Hacker News, all developers, or the whole year. The unit is a comment, not a person.
- Only comments where both reviewers agree on a stance label enter the stance shares, which is an easier subset than the full corpus.
- Topics come from BERTopic with an unassigned group, tested over five seeds. Topic names were drafted with an LLM and checked by us against example comments; they are readings of the topics, not validated labels.
- Quoted text is inline, so a comment may contain another person's words. Sarcasm and missing thread context were not audited systematically.
- Hacker News skews towards tech-industry voices.

## Troubleshooting

- `FileNotFoundError` about replies in notebook 02 or 02c: the reply files from the manual labeling step are missing (`results/replies/` for v1, `results/replies_v2/` for v2).
- 02c stops with "N labels missing": send the batches in `results/label_batches_v2_redo/`, append the replies to the same reply file, and run the cell again. A parse error names the file and line; fix that line in the reply file (do not edit the labels).
- Warning about names in notebook 04: `topic_names.csv` is missing or from an older run of notebook 01. Redo the naming step.
- `embedding cache is inconsistent` in notebook 03: re-run notebook 01. It rebuilds the cache whenever `comments.csv` changes.
- GoEmotions `top_k=None` rejected: use `return_all_scores=True` instead (comment in the notebook).
- `round N is already in dev_ids_private.csv` in notebook 02b: that round was already drawn. Use the next `ROUND`, or set `FORCE = True` only if nobody has used the round yet.
- `pool has X comments but Y are needed` in notebook 02b: not enough comments of that kind remain after earlier rounds. Lower that group's size in `PLAN`.
- Warning `fewer than 10 agreed-Mixed comments left for the audit` in notebook 02b: stop adding development rounds.
- 02b cell `FileNotFoundError` for the codebook: the path must be `codebook/codebook_v1.2_frozen.md` and start from the project root.
- `the audit sample is already drawn` in notebook 05: the sheets may be with the labelers. Set `FORCE = True` only if nobody has seen them.
- Notebook 05 stops with "the sheet does not contain exactly the assigned audit_ids" or an unknown label: fix that labeler's sheet in `filled/` (labels must be Benefit, Concern, Mixed, Neutral, Irrelevant or Unresolved).
- To recompute GoEmotions scores, delete `results/goemotions_scores.csv`.

## Reproducibility notes

- Seeds are set in each notebook's config cell. Notebook 01 saves its settings and package versions to `topic_run_config.json`; notebook 02 saves the reviewer details and a hash of the exact prompt to `labels_summary.json`; notebook 02c saves them to `labels_summary_v2.json` and `label_batches_v2_config.json` (with the SHA-256 of the codebook and of the prompt header).
- Notebook 02b saves each round's seed, group sizes, pool sizes and prompt hashes to `round<R>_config.json`. The LLM steps (discovery, codebook tests, relabeling) are manual, so the raw outputs must be saved unedited: `round2_runs/`, `validation_v1_2_runs/` and `replies_v2/`.
- Tag the commit of each frozen codebook (`codebook-v1.1`, `codebook-v1.2`) and record its SHA-256; the v2 analysis outputs are tagged `labels-v2-results`.
- Notebook 05 saves the seed, the strata sizes, each stratum's sampling fraction (n/N) and weight (N/n), and the codebook hash to `audit_config.json` and `audit_strata.csv`. The filled labeler sheets and the adjudication file are the record of the human decisions.
- The LLM labeling steps cannot be reproduced exactly. The raw replies are the record, so keep them.
- Run "Restart & Run All" before sharing notebooks 01, 03 and 04. Notebooks 02, 02b, 02c and 05 contain manual steps and saved draws: run their cells in order as described above instead.
