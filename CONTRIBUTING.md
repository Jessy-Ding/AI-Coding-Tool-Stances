# Working together

The main analysis uses `data/comments.csv` with 1,014 cleaned comments. Keep this input fixed. The proposal is `docs/Project_Proposal.docx`; `REPORT.md` describes the current results.

## Update an existing branch

Commit or stash your local work before merging. Tiantian's current remote branch is `tian`.

```bash
git fetch origin
git switch tian
git merge origin/main
```

Resolve any conflicts by reading both changes. Keep the current input data and notebook pipeline; preserve your own appendix work. Do not blindly choose all of one side. Push the updated branch after verification:

```bash
git push origin tian
```

## Appendix experiments

Put additional experiments in `appendix/` and write their outputs to `results/appendix/`. State the research question, input checksum, label definitions, model settings, evaluation split, and limitations. Do not overwrite the main topic names, labels, cached features or result tables.

`src/topic_sentiment_analysis.py` on `tian` belongs to the earlier pipeline. Check its expected input columns and result filenames before running it against the current analysis. A VADER label distribution is a sentiment proxy and must not be presented as validated stance prevalence.

Run the relevant notebook or script and verify saved outputs before proposing a merge into `main`. Use a pull request describing the experiment, what changed, and the checks performed.

## Shared files

Commit cleaned inputs, analysis code, necessary result files and source metadata. Keep API collection code, raw source exports, original platform IDs, credentials, local environments and notebook checkpoints out of the repository. `.gitignore` does not remove files already committed.

The review integration uses a squash commit so the original branch's raw `archive/` is not introduced into `main` history. The original Ran branch is left unchanged and still contains that archive. This does not erase files already pushed to another branch; history cleanup would require a separate coordinated operation. Do not force-push teammates' branches as part of ordinary syncing.
