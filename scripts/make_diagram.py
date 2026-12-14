#!/usr/bin/env python3
"""Draw the simulation architecture -> diagrams/phishing-simulation-architecture.png"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(11.5, 6.4))
ax.set_xlim(0, 11.5); ax.set_ylim(0, 6.4); ax.axis("off")


def box(x, y, w, h, title, lines, fc):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12", fc=fc, ec="#1f2933", lw=1.5))
    ax.text(x + w / 2, y + h - 0.27, title, ha="center", va="center", fontsize=10.5, weight="bold")
    for i, l in enumerate(lines):
        ax.text(x + w / 2, y + h - 0.6 - i * 0.27, l, ha="center", va="center", fontsize=8.4)


def arrow(p, q, label="", color="#3e4c59", off=(0, 0.14), style="-|>"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=15, lw=1.7, color=color))
    if label:
        ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], label, fontsize=8, ha="center", color=color)


ax.add_patch(FancyBboxPatch((0.2, 0.25), 11.1, 5.85, boxstyle="round,pad=0.02,rounding_size=0.15", fc="#f7f9fb", ec="#7b8794", lw=1.3, ls="--"))
ax.text(0.45, 5.9, "Closed lab: VirtualBox Internal Network 'labnet' 10.10.10.0/24 (no internet, no real inboxes)", fontsize=9, weight="bold", color="#52606d", va="center")

box(0.5, 2.3, 4.0, 2.9, "Kali VM 'attacker' (10.10.10.10)",
    ["GoPhish 0.12.1", "  admin panel 127.0.0.1:3333", "  campaigns, templates, landing page :8080",
     "Mailpit mail catcher", "  SMTP 127.0.0.1:1025, inbox :8025, POP3 :1110", "Analysis scripts (Python)"], "#e0eafc")
box(7.1, 2.3, 3.9, 2.9, "VM 'participant' (10.10.10.20)",
    ["Thunderbird (POP3 to Mailpit)", "Browser (landing page)", "Consenting participants P01..Pn", "Reads 5 emails, judges each",
     "Fills answer sheet and quiz"], "#e3f9e5")
box(0.5, 0.5, 4.0, 1.35, "Fictional organisation", ["Eselsa Technologies", "Reserved .example domains only"], "#fff8e1")
box(7.1, 0.5, 3.9, 1.35, "Outputs", ["GoPhish CSV + answer sheets + quiz scores", "-> summary, charts, report"], "#fde8e8")

arrow((4.5, 4.45), (7.1, 4.45), "1. email via Mailpit", "#2b6cb0")
arrow((7.1, 3.55), (4.5, 3.55), "2. click -> awareness page", "#c53030", off=(0, -0.28))
arrow((2.5, 2.3), (2.5, 1.85), "", "#3e4c59")
arrow((9.05, 2.3), (9.05, 1.85), "", "#3e4c59")
fig.savefig("diagrams/phishing-simulation-architecture.png", dpi=170, bbox_inches="tight", facecolor="white")
