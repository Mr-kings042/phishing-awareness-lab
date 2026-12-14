# Design and Implementation of a Phishing Awareness and Email Security Assessment System

A controlled phishing awareness simulation for the Tech4Youth Cybersecurity track (TechQuest, Cohort 1).
Author: Chibueze Okoh (Kingsley). Tutor: Dennis Egwu.

> **Ethics statement.** Closed lab only, consenting adult participants only, fictional organisation and `.example` domains,
> no credentials collected, no real email sent. See [docs/01_ETHICS_AND_CONSENT.md](docs/01_ETHICS_AND_CONSENT.md).

![Architecture](diagrams/phishing-simulation-architecture.png)

## Problem
Phishing is one of the most common ways attackers enter organisations, and organisations rarely know how well their people recognise it. This project measures recognition and response safely, then turns the findings into training and email-security recommendations.

## Objectives
Research techniques and indicators; build a controlled simulation; write awareness scenarios; run an authorised simulation with consenting participants; analyse responses; produce a detection guide; recommend email controls.

## Deliverables and where to find them

| Deliverable | File |
|---|---|
| Simulation architecture | [docs/03_ARCHITECTURE.md](docs/03_ARCHITECTURE.md), `diagrams/` |
| Sample phishing email scenarios | [docs/05_SCENARIOS.md](docs/05_SCENARIOS.md), `templates/`, `config/scenarios.json` |
| Simulation results and analysis | `results/` (summary, charts), report section 9 |
| Phishing detection awareness guide | [docs/Phishing_Awareness_Guide.pdf](docs/Phishing_Awareness_Guide.pdf) |
| Email security recommendations | [docs/08_RECOMMENDATIONS.md](docs/08_RECOMMENDATIONS.md) |
| Final assessment report | `report/` (and the PDF you submit) |
| Research | [docs/02_RESEARCH.md](docs/02_RESEARCH.md) |
| SPF, DKIM, DMARC analysis | [docs/07_EMAIL_AUTHENTICATION.md](docs/07_EMAIL_AUTHENTICATION.md) |

## Tools
GoPhish 0.12.1, Mailpit, Kali Linux, Thunderbird, `dig` and browser-based SPF/DKIM/DMARC tools, Python 3 (matplotlib, qrcode), VirtualBox.

## How to run it
1. Read the ethics document and get approval. 2. Follow [docs/04_SETUP_GUIDE.md](docs/04_SETUP_GUIDE.md).
3. Run the session as in [docs/06_RUN_THE_SIMULATION.md](docs/06_RUN_THE_SIMULATION.md). 4. Analyse:
```bash
python3 scripts/gophish_to_normalized.py -o results/normalized.csv --ids-from-local-part --scenario S1 results/raw_s1.csv ...
python3 scripts/analyze_results.py results/normalized.csv --scores results/scores.csv --outdir results
python3 scripts/check_headers.py saved_message.eml
```

## Status
Tooling, templates, scenarios, guide and documentation are complete. Simulation results appear in `results/` only after real sessions with consenting participants; none are included here.

## Repository layout
```
docs/        numbered guides, ethics/consent, awareness guide PDF
templates/   GoPhish email templates (S1 to S5) and the awareness landing page
config/      scenarios.json (used by the analysis script)
survey/      quizzes (versions A and B), answer key, answer sheet
scripts/     analyze_results.py, gophish_to_normalized.py, check_headers.py, make_qr.py, make_diagram.py
results/     your anonymised results (raw exports are git-ignored)
report/      report template
evidence/    screenshots (IDs only)
```
