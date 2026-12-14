# 01. Ethics, Consent and Data Handling

This project simulates deception, so it follows strict rules. Read this before anything else.

## Rules of engagement
1. **Consenting participants only.** Everyone who receives a simulated email has read and signed the consent form below before the simulation. Minimum age 18.
2. **Closed lab.** Emails are caught by a local mail server (Mailpit) and never leave the lab. No email is sent to the public, to real inboxes, or through a real email provider.
3. **No impersonation of real parties.** All organisations, people, domains and brands in the scenarios are fictional. Domains use the reserved `.example` ending, which cannot exist on the internet. No real company, bank, government body or email provider is imitated, and no real person's name is used as a sender.
4. **No credentials collected.** The landing page has no login form. GoPhish's "Capture Submitted Data" and "Capture Passwords" stay **off**. If a participant types a password anywhere in the lab, tell them to stop; nothing is stored.
5. **Anonymity.** Participants get IDs (P01, P02, ...). Names and real email addresses are never written to the repository, report or screenshots. The raw results folder is excluded in `.gitignore`.
6. **Voluntary and reversible.** Anyone can withdraw at any time and ask for their data to be deleted.
7. **Debrief everyone.** After the simulation, every participant learns which emails were simulated, what gave them away, and receives the awareness guide.
8. **Approval.** The instructor approves the plan, scenarios and participant list before the simulation starts: [instructor name, date].
9. **Stop rule.** Stop immediately if a message reaches anyone outside the consenting group.

## Data handling
| Data | Kept? | Where | Notes |
|---|---|---|---|
| Open/click events | Yes | GoPhish database (local), exported CSV | Linked only to participant IDs after export |
| Quiz scores and answer sheets | Yes | `results/` (not committed if raw) | Participant ID only |
| Real names and emails | No | Not stored | Use `P01@eselsa-lab.example` style addresses |
| Passwords | No | Never collected | Capture options are off |

Delete the GoPhish database and raw exports after the report is marked, unless the instructor asks you to keep them.

## Participant information and consent form

**Project:** Design and Implementation of a Phishing Awareness and Email Security Assessment System (Tech4Youth Cybersecurity track).
**Researcher:** Chibueze Okoh. **Supervisor:** Dennis Egwu.

**What this is.** A training exercise to see how people recognise suspicious emails. During one short session you will read several emails in a closed practice mailbox. Some are simulated phishing emails; some are genuine. You will decide which are which and fill in a short answer sheet and quiz. It takes about 25 minutes.

**What is recorded.** Whether you opened or clicked a link, your decisions, and your quiz scores, all under an ID number. No passwords or personal details are collected, and nothing is sent to your real email.

**Risks.** None beyond ordinary computer use. The links open a harmless training page.

**Your rights.** Taking part is voluntary. You can stop at any time and ask for your data to be deleted. Results are only shown as group totals.

**Consent.** I am 18 or over. I have read the information above, I understand that some emails in the session are simulated phishing, and I agree to take part.

| Participant ID | Signature | Date |
|---|---|---|
| P01 | | |

(Keep signed forms separate from the results. Do not photograph them for the repository.)

## Debrief script (read aloud at the end)
"Thank you. The emails you saw were part of a training exercise. These ones were simulated phishing: [list S1 to S4 by subject]. This one was genuine: [S5]. Here is what gave each one away. No one's performance will be reported by name. If you want your data removed, tell me today. Here is a guide you can keep."
