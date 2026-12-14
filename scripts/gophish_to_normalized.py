#!/usr/bin/env python3
"""Convert GoPhish results exports into the normalized CSV used by analyze_results.py.

In GoPhish open a campaign > "Export CSV" > Results. Do one campaign per scenario.
Participant e-mail addresses are replaced by a short hash so no personal data is stored.

Usage:
  python3 scripts/gophish_to_normalized.py -o results/normalized.csv --ids-from-local-part \
      --scenario S1 results/raw_s1.csv --scenario S2 results/raw_s2.csv

Judgement and confidence come from the answer sheets, not from GoPhish, so they are left blank
here: add them by hand (or merge a second CSV) before analysing.

Column names are matched case-insensitively. Unknown status values are printed so you can check them.
"""
import argparse
import csv
import hashlib
import sys

OUT_COLS = ["participant_id", "scenario", "opened", "clicked", "submitted", "reported", "judgement", "confidence"]


USE_LOCAL = False


def pid(email: str) -> str:
    if USE_LOCAL:  # anonymous lab addresses like p01@eselsa-lab.example become P01
        return email.split("@")[0].strip().upper()
    return "P-" + hashlib.sha256(email.strip().lower().encode()).hexdigest()[:6]


def yes(v: bool) -> str:
    return "yes" if v else "no"


def rows(path, scenario):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rd = csv.DictReader(fh)
        cols = {(c or "").strip().lower(): c for c in rd.fieldnames or []}
        if "email" not in cols or "status" not in cols:
            sys.exit(f"{path}: needs 'email' and 'status' columns, found {list(cols)}")
        for r in rd:
            status = (r[cols["status"]] or "").strip().lower()
            rep = (r.get(cols.get("reported", ""), "") or "").strip().lower() in ("true", "yes", "1")
            submitted = "submit" in status or status == "success"
            clicked = submitted or "click" in status
            opened = clicked or "open" in status
            if not any(k in status for k in ("sent", "open", "click", "submit", "success", "report", "scheduled", "sending", "error")):
                print(f"note: unknown status '{status}' in {path}", file=sys.stderr)
            if "report" in status:
                rep = True
            opened = opened or rep  # a participant must have seen the email to report it
            yield {"participant_id": pid(r[cols["email"]]), "scenario": scenario,
                   "opened": yes(opened), "clicked": yes(clicked), "submitted": yes(submitted),
                   "reported": yes(rep), "judgement": "", "confidence": ""}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--ids-from-local-part", action="store_true",
                    help="use the part before @ (p01 -> P01). Only for anonymous lab addresses, never real ones")
    ap.add_argument("--scenario", action="append", nargs=2, metavar=("ID", "CSV"), required=True)
    a = ap.parse_args()
    global USE_LOCAL
    USE_LOCAL = a.ids_from_local_part
    n = 0
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=OUT_COLS)
        w.writeheader()
        for sid, path in a.scenario:
            for r in rows(path, sid):
                w.writerow(r)
                n += 1
    print(f"Wrote {n} rows to {a.out}")


if __name__ == "__main__":
    main()
