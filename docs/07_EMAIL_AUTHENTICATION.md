# 07. Email Authentication Analysis: SPF, DKIM and DMARC

The closed lab cannot test real email authentication (it has no real DNS or sending domain). So this part is a separate analysis using **public DNS records** and **sample message headers**, which answers the project's SPF/DKIM/DMARC activity.

## What each one does

| Control | Question it answers | Published in DNS as |
|---|---|---|
| **SPF** | Is this server allowed to send mail for the domain in the envelope sender? | TXT record on the domain starting `v=spf1` |
| **DKIM** | Was the message signed by the domain, and is it unaltered? | TXT record at `<selector>._domainkey.<domain>` holding a public key |
| **DMARC** | Do SPF or DKIM pass **and align** with the visible From domain, and what should receivers do if not? | TXT record at `_dmarc.<domain>` starting `v=DMARC1` |

None of them prove a message is trustworthy. A criminal can register `eselsa-support.example`, publish perfect SPF, DKIM and DMARC for it, and pass every check. They mainly stop **exact-domain spoofing** (sending as the real `eselsa.example`).

## Part A: look up a domain's records (read-only, any domain)

Use a domain you own, or a large public domain for study (reading public DNS records is harmless). On Kali:

```bash
dig +short TXT example.org                    # look for v=spf1 ...
dig +short TXT _dmarc.example.org             # look for v=DMARC1; p=...
dig +short TXT selector1._domainkey.example.org   # DKIM: you need the selector (found in a message's DKIM-Signature "s=")
dig +short MX example.org                     # mail servers for the domain
```

Replace `example.org` with the domain you study. Record the output in a table:

| Domain | SPF record | SPF ending (`-all` fail, `~all` soft fail, `?all` neutral, `+all` allow all) | DMARC policy (`p=none`, `quarantine`, `reject`) | Reports (`rua=`) | Verdict |
|---|---|---|---|---|---|
| [domain] | [value] | [~all / -all] | [p=...] | [yes/no] | [strong / partial / weak, and why] |

**How to judge:** a strong setup has SPF ending `-all` or `~all`, a DKIM key, and DMARC at `quarantine` or `reject` with `rua` reporting. `p=none` only monitors and does not protect. Missing records mean attackers can spoof the exact domain more easily.

Browser-based tools that do the same (and explain the result): MXToolbox (SPF, DKIM, DMARC lookups), Google Admin Toolbox *Messageheader*, and mail-tester.com for a test message. Use them on your own domain or own test mail only. Take a screenshot of each result.

## Part B: read the headers of a message

Open a message in Thunderbird, press `Ctrl+U`, and look for:

| Header | What to read |
|---|---|
| `Authentication-Results:` | The receiving server's verdict: `spf=pass/fail`, `dkim=pass/fail`, `dmarc=pass/fail` |
| `Received:` | The path through servers, newest at the top; read bottom-up for the origin |
| `From:` vs `Return-Path:` vs `Reply-To:` | Mismatches are a red flag |
| `DKIM-Signature:` | `d=` is the signing domain, `s=` the selector |
| `Message-ID:` | Domain should match the sender's infrastructure |

Then run the triage script on the saved `.eml`:

```bash
python3 scripts/check_headers.py saved_message.eml
```

### Worked example (made-up headers, fictional domains)

```
From: "Eselsa IT Helpdesk" <helpdesk@eselsa-it-support.example>
Reply-To: reply@mailbox-collect.example
Return-Path: <bounce@other-sender.example>
Authentication-Results: mx.lab.example; spf=fail smtp.mailfrom=other-sender.example; dkim=none; dmarc=fail header.from=eselsa-it-support.example
```

Reading: SPF fails (sending server not authorised), no DKIM signature, DMARC fails; the Reply-To and Return-Path point to other domains than the From address. Any one of these is suspicious; together they point to a spoofed or deceptive message.

## Part C: what Eselsa (a real organisation) should publish

```
eselsa.example.            TXT  "v=spf1 include:_spf.mailprovider.example -all"
selector1._domainkey...    TXT  "v=DKIM1; k=rsa; p=<public key>"
_dmarc.eselsa.example.     TXT  "v=DMARC1; p=none; rua=mailto:dmarc-reports@eselsa.example"   # start here
```

Roll out DMARC in stages: monitor (`p=none`) while reading the reports, fix legitimate senders, then move to `p=quarantine`, then `p=reject`. Also register or block obvious lookalike domains and consider authenticating subdomains.

## Part D: what to put in the report
- The table of two or three domains you analysed, with your verdicts.
- One annotated header (the worked example, or a real one from your own mailbox with addresses blurred).
- A paragraph on the limits: authentication proves *who sent it*, not *whether it is safe*, and does not stop lookalike domains.
