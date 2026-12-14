# 03. Simulation Architecture

![Architecture](../diagrams/phishing-simulation-architecture.png)

## Design goals
- **Closed:** nothing leaves the lab, so no real person can be deceived.
- **Measurable:** every click is recorded; every judgement is written on an answer sheet.
- **Safe:** no credential capture, anonymous participants, fictional organisation.
- **Low cost and repeatable:** only free tools, scripts for analysis.

## Components

| Component | Where | Purpose |
|---|---|---|
| GoPhish 0.12.1 | Kali VM `attacker` (10.10.10.10) | Builds the campaigns, sends the emails, records opens and clicks, serves the landing page |
| Mailpit | Same VM | Local mail server. Accepts what GoPhish sends (SMTP port 1025), shows it in a web inbox (port 8025), and delivers nothing outside the lab |
| Awareness landing page | GoPhish (port 8080) | The "this was a simulation" page shown after a click |
| Participant workstation | VM `participant` (10.10.10.20, any Linux VM with Thunderbird and a browser) | Where participants read the mail, using Thunderbird against Mailpit, and decide |
| Answer sheet and quiz | Paper or form | Judgement, confidence, indicators, action, pre/post knowledge |
| Analysis scripts | Kali VM | Convert GoPhish CSV, compute rates, draw charts, triage `.eml` files |

## Data flow
1. The researcher creates the **sending profile** (SMTP to Mailpit), **users and groups** (anonymous addresses), **email templates** and the **landing page** in GoPhish.
2. A **campaign** per scenario sends one email per participant to Mailpit.
3. The participant opens Thunderbird (or the Mailpit web inbox), reads the email, and either ignores, reports to the tutor, replies, or clicks. A click goes to the GoPhish landing page, which records it and shows the awareness message.
4. The participant fills the **answer sheet**. The researcher exports GoPhish results and combines them with the sheets.
5. Scripts produce the summary and charts for the report. After the session, the **debrief** and the awareness guide are given.

## Network
VirtualBox Internal Network `labnet`, 10.10.10.0/24, no internet route during the simulation. Mailpit's SMTP port listens only on 127.0.0.1 so no other machine can send through it.

## Alternative (not recommended)
Sending to participants' real inboxes needs a real SMTP provider and a public landing page. It raises deliverability, reputation and consent problems, and the instructor must approve it in writing. Use the closed lab unless there is a specific reason not to.

## Limitations of the design
- Participants know they are in an exercise, so behaviour may be more careful than in real life (the Hawthorne effect).
- Small sample sizes mean results are indicative, not statistically significant.
- The closed mailbox cannot test real spam filters or email authentication; those are analysed separately (see doc 07).
