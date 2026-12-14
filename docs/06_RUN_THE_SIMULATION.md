# 06. Running the Authorised Simulation

## Before the day
- [ ] Instructor approval recorded (`01_ETHICS_AND_CONSENT.md`, rule 8)
- [ ] 5 to 15 consenting adult participants recruited (classmates, friends); consent forms signed; IDs P01, P02, ... assigned
- [ ] Setup guide completed, dry run passed, dry-run campaign deleted
- [ ] Pre-quiz copies ready (`survey/quiz_versions_AB.md`, version A) and answer sheets printed or opened (`survey/answer_sheet.md`)
- [ ] Snapshot of both VMs taken; Mailpit inbox cleared; GoPhish campaigns for S5, S1, S3, S2, S4 ready but not launched

## Session plan (about 30 minutes per participant, or 5 in a group at separate screens)

| Step | Minutes | What happens |
|---|---|---|
| 1 | 3 | Welcome, explain consent, participant signs |
| 2 | 5 | **Pre-quiz** (version A), no discussion |
| 3 | 15 | **Simulation:** participant reads the 5 emails in Thunderbird. For each, they fill one row of the answer sheet: judgement (phish / legit / unsure), confidence 1 to 5, the clues they noticed, and what they would do |
| 4 | 5 | **Debrief:** reveal which were simulated, go through the clues, hand over the awareness guide |
| 5 | 5 | **Post-quiz** (version B), then feedback questions |

Why a different quiz version afterwards: it avoids rewarding memory of the same questions.

## Launching the campaigns
Launch the campaigns **one at a time, in this order**: S5, S1, S3, S2, S4, waiting until the participant has judged each email. The participant should not know in advance how many emails are simulated.
Per email, the participant may: **ignore**, **report** (tell the researcher "I would report this"), **reply** (say so on the sheet) or **click** (clicking is allowed and expected; it shows the awareness page).
Do not coach during the exercise. If a participant asks "is this real?", answer "decide as you would on a normal day".

## After each session
1. Note the time and participant ID. Save the Mailpit inbox state if needed (screenshots with IDs only).
2. Store the signed consent form separately from the results.
3. Enter the answer sheet into `results/answer_sheets.csv` (one row per participant per scenario: `participant_id, scenario, judgement, confidence, action, clues`).
4. Enter quiz scores into `results/scores.csv`: `participant_id, pre_score, post_score`.

## After all sessions: export and analyse
1. In GoPhish, open each campaign > **Export CSV > Results**. Save as `results/raw_s1.csv`, `raw_s2.csv`, ... (these raw files are git-ignored because they contain addresses).
2. Convert them (the anonymous lab addresses p01@eselsa-lab.example become IDs P01, P02, ...; without the flag, hashed IDs are used instead):
   ```bash
   python3 scripts/gophish_to_normalized.py -o results/normalized.csv --ids-from-local-part \
       --scenario S1 results/raw_s1.csv --scenario S2 results/raw_s2.csv \
       --scenario S5 results/raw_s5.csv
   ```
   S3 and S4 have no GoPhish link, so add their rows by hand (from the answer sheets and the `http.server` log).
3. The converter blanks `judgement` and `confidence`. Fill those columns in from your answer sheets (match by scenario and participant).  The IDs match because both use P01, P02, ...
4. Run the analysis:
   ```bash
   python3 scripts/analyze_results.py results/normalized.csv --scores results/scores.csv --outdir results
   ```
5. Use `results/summary.md`, `rates_by_scenario.png` and `scores_pre_post.png` in the report.

## What to write about the results (guidance)
- Report counts with percentages (for example "2 of 8 clicked"). Do not claim statistical significance with a handful of people.
- Compare scenarios: which lever worked best on your group (urgency? authority? curiosity?). Which red flags were noticed most and least (from the clues column)?
- Look at the control (S5): how many people called a genuine email phishing? Over-suspicion has a cost too.
- Confidence versus correctness: were people confident when wrong?
- Before and after quiz: did understanding change? Remember the debrief and guide happened between the quizzes, so improvement is expected, and it does not prove behaviour changes in real life.
- Limitations: small sample, participants knew it was an exercise, a closed mailbox, the same people evaluated twice.
