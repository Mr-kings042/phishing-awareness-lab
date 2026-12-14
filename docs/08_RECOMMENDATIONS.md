# 08. Email Security Recommendations

Layered controls, because no single one stops phishing. Adjust the priority from your own results.

## 1. Technical controls
| Control | What to do | Why |
|---|---|---|
| Email authentication | Publish SPF, sign with DKIM, deploy DMARC (monitor, then quarantine, then reject) | Stops exact-domain spoofing |
| Email filtering | Use a secure email gateway or the provider's anti-phishing policies; scan attachments and rewrite or sandbox links | Catches known bad senders, links and files before they reach users |
| External-sender banner | Add a visible "EXTERNAL" tag | Helps users spot fake internal mail |
| Lookalike-domain protection | Register or monitor close variants of your domain; enable impersonation protection for executives | Reduces S2 and S3 type attacks |
| Multi-factor authentication | Require MFA everywhere, preferring phishing-resistant methods (passkeys, security keys) | A stolen password alone is no longer enough |
| Block risky attachments | Block executable, script, disk image and macro file types; open unknown files in a sandbox | Stops malware delivery |
| Safe QR handling | Policy and training: do not scan QR codes from email; use gateway features that decode QR codes where available | Addresses quishing (S4) |
| Endpoint protection and patching | Keep browsers, email clients and OS updated; use endpoint detection | Limits damage from a click |
| DNS and web filtering | Block newly registered and known malicious domains | Cuts off fake sign-in pages |

## 2. Process controls
| Control | What to do |
|---|---|
| Payment verification | Any payment, gift card or bank detail change must be confirmed by a second person through a known phone number (stops S3) |
| Easy reporting | Add a one-click "Report phishing" button; tell people exactly whom to contact; thank reporters |
| Incident response | Document what to do after a click: isolate the device, reset the password, review sign-ins, check for forwarding rules |
| Least privilege | Admin accounts must not read email or browse the web |
| Simulation approvals | Run future simulations with written approval, consent and a debrief, and mark them with a header so the security team can recognise them |

## 3. People controls
- Short, regular awareness training with real examples, not once a year.
- Teach the routine: **Stop, Look, Verify, Report** (see the awareness guide).
- Practise with simulations like this one, and never punish people who click; praise those who report. Fear reduces reporting.
- Teach that polished emails can still be fake: spelling is no longer a reliable test (CISA).
- Measure and improve: track **report rate** as much as click rate, and repeat the exercise after training.

## 4. Priority for Eselsa based on this exercise
Fill this from your results:

| Priority | Recommendation | Evidence from the simulation |
|---|---|---|
| 1 | [e.g. payment verification procedure] | [e.g. X of N participants would have complied with S3] |
| 2 | [e.g. MFA and report button] | [e.g. click rate on S1] |
| 3 | [e.g. DMARC rollout] | [e.g. Part A analysis] |
| 4 | [e.g. QR code guidance] | [e.g. S4 results] |

## 5. How to measure improvement
Repeat the simulation after training with similar scenarios. Compare: click rate (should fall), report rate (should rise), correct-judgement rate (should rise), false-positive rate on genuine mail (should not rise sharply), and time to report.
