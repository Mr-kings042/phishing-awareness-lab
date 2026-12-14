#!/usr/bin/env python3
"""Defensive e-mail triage: list phishing indicators found in a saved message (.eml).

How to get an .eml: in Thunderbird open the message > right-click > Save As, or press Ctrl+U to view the
source and save it. Analyse only messages from your own lab or your own mailbox.

It reports, without sending or fetching anything:
  - From / Reply-To / Return-Path domain mismatches
  - SPF, DKIM and DMARC results recorded in the Authentication-Results header (if any)
  - Links whose visible text names a different domain than the real destination
  - Urgency or pressure wording, and risky attachment types

It is a teaching aid that shows what a careful reader should check, not a security product.

Usage:  python3 scripts/check_headers.py message.eml
"""
import re
import sys
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
from urllib.parse import urlparse

URGENT = ["urgent", "immediately", "within 24 hours", "expires today", "final notice", "act now", "account will be",
          "suspended", "verify your", "confirm your", "do not tell", "keep this confidential", "gift card"]
FILE_EXT = {"pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx", "png", "jpg", "jpeg", "txt", "csv", "zip"}
RISKY_EXT = (".exe", ".scr", ".js", ".vbs", ".iso", ".img", ".lnk", ".html", ".htm", ".docm", ".xlsm", ".zip", ".rar", ".jar")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self._href, self._text = [], None, []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href, self._text = dict(attrs).get("href"), []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.links.append((self._href, "".join(self._text).strip()))
            self._href = None


def domain_of(addr):
    m = re.search(r"@([A-Za-z0-9.\-]+)", addr or "")
    return m.group(1).lower() if m else ""


def host_of(url):
    return (urlparse(url).hostname or "").lower()


def main(path):
    msg = BytesParser(policy=policy.default).parse(open(path, "rb"))
    flags, info = [], []
    frm, rt, rp = msg["From"] or "", msg["Return-Path"] or "", msg["Reply-To"] or ""
    fd, rtd, rpd = domain_of(str(frm)), domain_of(str(rt)), domain_of(str(rp))
    info.append(f"From: {frm}")
    info.append(f"Reply-To: {rp or '(none)'}   Return-Path: {rt or '(none)'}")
    if rpd and fd and rpd != fd:
        flags.append(f"Reply-To domain ({rpd}) differs from From domain ({fd}): replies go somewhere else")
    if rtd and fd and rtd != fd:
        flags.append(f"Return-Path domain ({rtd}) differs from From domain ({fd})")
    disp = re.sub(r"<.*?>", "", str(frm)).strip().strip('"')
    if "@" in disp:
        flags.append("Display name itself contains an e-mail address")

    auth = " ".join(str(h) for h in msg.get_all("Authentication-Results", []))
    if auth:
        for mech in ("spf", "dkim", "dmarc"):
            m = re.search(rf"\b{mech}=(\w+)", auth, re.I)
            res = m.group(1).lower() if m else "not present"
            info.append(f"{mech.upper()}: {res}")
            if res not in ("pass", "not present"):
                flags.append(f"{mech.upper()} result is '{res}'")
    else:
        info.append("Authentication-Results header: not present (cannot confirm SPF/DKIM/DMARC from this file)")

    body_text, atts = "", []
    for part in msg.walk():
        ctype = part.get_content_type()
        fn = part.get_filename()
        if fn:
            atts.append(fn)
        elif ctype in ("text/plain", "text/html"):
            try:
                body_text += part.get_content()
            except Exception:
                pass
            if ctype == "text/html":
                lp = Links()
                lp.feed(part.get_content())
                for href, text in lp.links:
                    h = host_of(href)
                    shown = re.search(r"([A-Za-z0-9\-]+\.)+[A-Za-z]{2,}", text)
                    file_like = shown and shown.group(0).lower().rsplit(".", 1)[-1] in FILE_EXT
                    if shown and not file_like and h and shown.group(0).lower().lstrip("www.") not in h:
                        flags.append(f"Link text '{text}' points to a different host: {h}")
                    if h and re.fullmatch(r"\d+\.\d+\.\d+\.\d+", h):
                        flags.append(f"Link goes to a raw IP address: {href}")
                    if h and fd and h != fd and not h.endswith("." + fd):
                        info.append(f"Link host {h} is not the sender's domain {fd}")
    low = (str(msg["Subject"]) + " " + body_text).lower()
    hits = [w for w in URGENT if w in low]
    if hits:
        flags.append("Urgency or pressure wording: " + ", ".join(hits))
    for fn in atts:
        info.append(f"Attachment: {fn}")
        if fn.lower().endswith(RISKY_EXT) or re.search(r"\.\w{2,4}\.\w{2,4}$", fn):
            flags.append(f"Risky or double-extension attachment: {fn}")

    print(f"File: {path}\nSubject: {msg['Subject']}")
    print("\n".join(info))
    print(f"\nIndicators found: {len(flags)}")
    for f in flags:
        print(" -", f)
    if not flags:
        print(" (none found by these checks; this does not prove the message is safe)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
