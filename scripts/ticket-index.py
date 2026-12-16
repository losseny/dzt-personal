#!/usr/bin/env python3
"""Maak INDEX-tickets.md: per ticketsleutel (SER-..., PRO-...) in welke bestanden hij voorkomt.

Gebruik vanuit de hoofdmap: python3 -I scripts/ticket-index.py
"""
import collections
import re
import subprocess

UIT = "INDEX-tickets.md"
bestanden = subprocess.check_output(
    ["git", "-c", "core.quotepath=off", "ls-files", "-co", "--exclude-standard", "*.md"], text=True).splitlines()
waar = collections.defaultdict(collections.Counter)
for b in bestanden:
    if b in (UIT, "CLAUDE.md") or b.startswith((".claude/", "_sjablonen/")):
        continue
    with open(b, encoding="utf-8") as f:
        waar_b = re.findall(r"\b(SER|PRO)-(\d+)\b", f.read())
    for soort, nr in waar_b:
        waar[soort, int(nr)][b] += 1


def rang(b):
    """Dossiers eerst, dan bronnen en mail, dan de planning."""
    return 2 if b.startswith("planning/") else 1 if "/mail/" in b or "/bronnen/" in b else 0


with open(UIT, "w", encoding="utf-8") as f:
    f.write("# Index op ticketnummer\n\nGemaakt door `scripts/ticket-index.py`; niet met de hand aanpassen. "
            "Dossiers staan vooraan, daarna mail en bronnen,\ndan de planning. De actuele stand van een ticket "
            "staat in het portaal.\n\n| Ticket | Komt voor in |\n|---|---|\n")
    for (soort, nr), c in sorted(waar.items()):
        lijst = sorted(c, key=lambda b: (rang(b), -c[b], b))
        f.write(f"| {soort}-{nr} | " + ", ".join(f"[{b.rsplit('/', 1)[-1][:-3]}]({b})" for b in lijst) + " |\n")
print(len(waar), "tickets")
