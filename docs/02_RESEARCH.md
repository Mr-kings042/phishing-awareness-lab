# 02. Research: Phishing Techniques and Indicators

## What phishing is
Phishing is a social engineering attack in which a criminal poses as a trusted person or organisation to trick someone into giving up information, money or access, or into running malicious software. It works on human behaviour more than on technical flaws.

## Why it matters
- The 2025 Verizon Data Breach Investigations Report found the human element involved in about **60%** of breaches. Phishing was the **third most common initial access vector at 16%**, behind stolen credentials (22%) and exploitation of vulnerabilities (20%). *(Figures as summarised in the Optery analysis of the report; check the original report for the exact wording.)*
- CISA notes that spelling and grammar errors are no longer a reliable sign, because AI tools can produce polished messages.

## Common techniques

| Technique | What happens | Example |
|---|---|---|
| Mass (bulk) phishing | Generic message to many people | "Your parcel could not be delivered" |
| Spear phishing | Targeted at a person using details about them | Message naming your manager and project |
| Whaling | Spear phishing aimed at senior executives | Fake legal notice to a director |
| Business email compromise (BEC) | Impersonates an executive or supplier to redirect payments or obtain data | "Buy gift cards, keep it quiet" |
| Clone phishing | Copy of a real earlier email with a malicious link or file swapped in | "Resending the document, new link" |
| Smishing / vishing | Same tricks by SMS or phone call | Bank "fraud team" call |
| Quishing | Malicious QR code in an email or poster, hiding the link | QR "to reschedule delivery" |
| Credential harvesting | Fake sign-in page that captures passwords | "Your password expires today" |
| Malicious attachment | File that runs code or leads to a fake page | `invoice.pdf.exe`, macro documents |
| Adversary-in-the-middle | Fake site relays the real login, stealing the session even with a password code | Looks like a real sign-in page |

## Psychological levers (NCSC)
The UK National Cyber Security Centre lists these tell-tale signs: **authority** (claims to be official), **urgency** (short deadline), **emotion** (fear, hope, curiosity), **scarcity** (limited offer) and **current events** (news, seasonal timing such as tax).

## Indicators of a phishing email

**Sender and headers**
- Display name looks right but the address or domain is a lookalike or unrelated.
- Reply-To or Return-Path differs from the From address.
- SPF, DKIM or DMARC checks fail (visible in the message headers).

**Content**
- Generic greeting ("Dear user").
- Urgent threats or deadlines, or requests for secrecy.
- Requests for passwords, codes, payments or gift cards.
- Unexpected attachments or documents.

**Links and attachments**
- The text shows one address and the real destination is different (hover to check).
- Shortened links, raw IP addresses, or unfamiliar domains.
- QR codes that replace a visible link.
- Double extensions (`invoice.pdf.exe`) or archive, script and macro file types.

**Context**
- Unexpected message from someone who does not normally contact you this way.
- Requests that bypass normal procedure.

## What to do (CISA and NCSC)
1. **Recognize** the signs. 2. **Resist**: do not click links or open attachments, and do not reply. 3. **Verify** independently: contact the organisation through its official website or a number you already know, never using details in the message. 4. **Report** using the report-phishing button or your IT contact. 5. **Delete** the message.

## Sources
- CISA, *Recognize and Report Phishing*: https://www.cisa.gov/secure-our-world/recognize-and-report-phishing
- UK NCSC, *Spot scam emails, text messages and phone calls*: https://www.ncsc.gov.uk/collection/phishing-scams/spot-scams
- Verizon, *2025 Data Breach Investigations Report* (figures via Optery summary): https://www.optery.com/phishings-role-in-breaches-behind-the-numbers-of-verizons-2025-dbir/
- GoPhish documentation: https://docs.getgophish.com/user-guide/installation
- Mailpit documentation: https://mailpit.axllent.org/docs/
