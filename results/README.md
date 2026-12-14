# Results folder

Put your real data here (anonymous IDs only):

| File | Columns |
|---|---|
| `answer_sheets.csv` | participant_id, scenario, judgement, confidence, action, clues |
| `scores.csv` | participant_id, pre_score, post_score |
| `normalized.csv` | made by `gophish_to_normalized.py`, then judgement and confidence filled in |
| `summary.md`, `*.png` | made by `analyze_results.py` |

Raw GoPhish exports (`raw_*.csv`) hold email addresses and are git-ignored. Do not commit them. Do not put results here that you did not collect from real, consenting participants.
