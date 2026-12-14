#!/usr/bin/env python3
"""Make the QR code image for scenario S4 (parcel notice) from your GoPhish landing-page URL.

GoPhish creates one tracking link per participant, and a QR image cannot be different for each person. So S4
uses ONE shared link instead: serve the awareness page with
    python3 -m http.server 8081 --directory templates/landing
and encode http://<lab-ip>:8081/ in the QR code. The server's request log (one line per visit, with the
visitor's IP) is your click evidence; combine it with the answer sheets. See docs/05_SCENARIOS.md.

Usage:  python3 scripts/make_qr.py "http://10.10.10.10:8081/" templates/qr_s4.png
"""
import sys

import qrcode

if len(sys.argv) != 3:
    sys.exit(__doc__)
img = qrcode.make(sys.argv[1])
img.save(sys.argv[2])
print(f"Saved {sys.argv[2]} encoding {sys.argv[1]}")
