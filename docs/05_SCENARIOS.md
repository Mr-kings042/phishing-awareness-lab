# 05. Phishing Awareness Scenarios

All scenarios use the fictional company **Eselsa Technologies** and reserved `.example` domains. Templates are in `templates/`. Machine-readable definitions are in `config/scenarios.json` (used by the analysis script).

Order of delivery: S5, S1, S3, S2, S4 (a genuine email first so participants do not assume every message is a trap, with the hardest last).

## S1. IT password expiry (easy): `email_S1_password_expiry.html`
- **Technique:** credential phishing using authority and urgency.
- **Sender shown:** IT Helpdesk <helpdesk@eselsa-it-support.example> (the company's real domain in this story is `eselsa.example`).
- **Red flags:** lookalike sender domain, "Dear user", 24-hour deadline, threat of suspension, link text (`portal.eselsa.example`) does not match the destination.
- **Correct action:** do not click; verify with IT through a known channel; report.

## S2. HR code of conduct (medium): `email_S2_hr_policy.html`
- **Technique:** targeted pretext using the participant's first name and a plausible business reason.
- **Sender shown:** HR Department <hr@eselsa-hr.example>.
- **Red flags:** domain differs from the company's, unexpected document request, deadline pressure, link label ("secure view") hides a different destination.
- **Correct action:** open the HR portal yourself (not the link) or ask HR; report.

## S3. Executive gift cards (medium, no link): `email_S3_gift_cards.html`
- **Technique:** business email compromise using authority and secrecy.
- **Sender shown:** Chidi Eze (Managing Director) <chidi.eze.md@eselsa-mail.example> (fictional person).
- **Red flags:** executive display name with a free-form address, request for secrecy, unusual payment method, "cannot take calls", pressure to act.
- **Correct action:** call or message the director on a known number; do not buy anything; report.
- **Measurement:** there is no link to click. Record whether the participant *replied* (answer sheet), *reported*, or *ignored*.

## S4. Parcel notice with QR code (hard): `email_S4_parcel_qr.html`
- **Technique:** quishing using curiosity and a QR code that hides the destination.
- **Sender shown:** Eselsa Courier Desk <deliveries@eselsa-courier.example>.
- **Red flags:** unexpected delivery, QR instead of a link, vague details, unfamiliar sender domain.
- **Correct action:** do not scan; check with the supposed sender through official channels; report.
- **How to run it:**
  1. Serve the awareness page on a shared link: `python3 -m http.server 8081 --directory templates/landing` (from the repo root on `attacker`).
  2. Create the QR image: `python3 scripts/make_qr.py "http://10.10.10.10:8081/" templates/qr_s4.png`.
  3. Attach `qr_s4.png` to the S4 email template in GoPhish.
  4. The terminal running `http.server` logs every visit with the visitor's IP. Save it as the click evidence and match it with the answer sheets. (GoPhish cannot track this one, because a QR image cannot carry a different link per participant.)

## S5. Genuine training reminder (control): `email_S5_genuine_reminder.html`
- **Purpose:** a legitimate email. It shows whether people have become suspicious of everything (false positives), which is as harmful as clicking everything.
- **Sender:** Training Office <training@eselsa-training.example>, consistent with the other genuine content and mentions "as announced in class".
- **Correct action:** treat as legitimate; no click is needed (it has no link).
- **Note:** no link and no deception; the point is how participants *judge* it.

## Design notes
| Scenario | Lever (NCSC) | Link tracked by GoPhish? | Difficulty |
|---|---|---|---|
| S1 | Authority, urgency | Yes | Easy |
| S2 | Authority, urgency | Yes | Medium |
| S3 | Authority, scarcity of time, secrecy | No (reply or report) | Medium |
| S4 | Curiosity | No (server log) | Hard |
| S5 | None (genuine) | n/a | Control |

Before the session, run each email through `python3 scripts/check_headers.py` after saving it from Thunderbird, to confirm the indicators you claim are really present.

**Lab artefact to mention in your report:** in the lab every link points to the lab server's IP address, so `check_headers.py` reports "link goes to a raw IP address" for S1 and S2. In a real attack that would be a red flag; here it is only how the closed lab is built. Describe the scenario's other indicators, which are the ones participants are meant to find.
