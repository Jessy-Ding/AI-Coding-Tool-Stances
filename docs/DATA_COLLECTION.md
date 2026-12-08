# Data collection

This note records how the 1,014-comment dataset was collected and prepared. The counts were checked against the original local collection log and packaging records.

## Thread and comment selection

We used the public Algolia HN Search API with six queries: `AI coding`, `coding assistant`, `AI programmer`, `LLM code`, `vibe coding`, and `Copilot`. The date filter covered 9 October 2025 inclusive to 9 October 2026 exclusive, in America/Los_Angeles, for both threads and comments.

Each thread search returned up to 50 results from its first page, restricted to threads with at least 30 comments. Two threads were manually selected per query for their relevance and discussion content, giving 12 distinct threads. Selection was completed before fetching their comments.

For each selected thread, we requested the first page of comments ordered newest first, capped at 100 candidates. Retrieval used thread membership and the date window. The 12 requests returned 1,108 candidate comments in total.

## Cleaning and filtering

Initial cleanup converted HTML to prose, replaced code blocks with `[CODE_BLOCK]`, and redacted URLs, email addresses, and mentions. The collector then checked for empty text, fewer than 10 words, and duplicate text, in that order. Word counts used the collector's regular-expression tokenization of this initially cleaned prose; duplicate detection used case-insensitive exact text matching.

| Collection stage | Comments |
|---|---:|
| Retrieved candidates | 1,108 |
| Removed: empty text | 0 |
| Removed: fewer than 10 words | 94 |
| Removed: duplicate text | 0 |
| Retained after collection filters | 1,014 |
| Final shared dataset | 1,014 |

A subsequent privacy pass applied contextual and pattern-based redactions while preserving capitalization, punctuation, and negation. The package assigned random comment and thread keys, shuffled rows with seed 2026, and retained all 1,014 comments. The shared CSV contains `doc_id`, `thread_group`, and `text`.

## Dataset record

The analysis input is [`data/comments.csv`](../data/comments.csv); [`data/dataset_info.json`](../data/dataset_info.json) records its fields, search terms, date window, and checksum. The file has 1,014 rows across 12 random thread groups and the following SHA-256:

```text
4d5ec8b30c59348e41236a6cf15cf792b66a896d5c54cddd168e7addbebc6fd4
```

This summary contains aggregate collection counts and selection rules. The analysis notebooks start from this cleaned snapshot.
