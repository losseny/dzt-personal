#!/usr/bin/env python3
"""Zet de chats met Claude Code van één dag op een tijdlijn.

Leest alle transcripties in ~/.claude/projects/*/*.jsonl, neemt de berichten van
Losseny (type "user", geen meta-berichten, geen tool-uitvoer) van de gevraagde dag
(Nederlandse tijd) en groepeert ze in werkblokken: een nieuw blok begint na een
pauze van meer dan --pauze minuten.

Alleen lezen. Schrijft niets weg. Gebruik:
    python3 -I dag-uit-transcripties.py 2026-12-07 [--pauze 30] [--tekens 120]
    python3 -I dag-uit-transcripties.py 2026-12-07 --log

Met --log: een regel per stuk aaneengesloten werk in één chat. Een regel loopt tot de
volgende regel; de laatste regel van een blok stopt bij het laatste bericht.
"""
import argparse
import glob
import json
import os
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

NL = ZoneInfo("Europe/Amsterdam")


def tekst_van(message):
    """Geef de tekst van een gebruikersbericht, of None als het tool-uitvoer is."""
    content = (message or {}).get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        delen = []
        for item in content:
            if not isinstance(item, dict):
                continue
            if item.get("type") == "tool_result":
                return None
            if item.get("type") == "text":
                delen.append(item.get("text", ""))
        return "\n".join(delen) if delen else None
    return None


def lees(dag, root):
    berichten = []
    titels = {}
    for pad in glob.glob(os.path.join(root, "*", "*.jsonl")):
        try:
            f = open(pad, encoding="utf-8")
        except OSError:
            continue
        with f:
            for regel in f:
                try:
                    d = json.loads(regel)
                except ValueError:
                    continue
                sessie = d.get("sessionId") or d.get("session_id")
                if d.get("type") == "ai-title" and d.get("aiTitle") and sessie:
                    titels[sessie] = d["aiTitle"]
                if d.get("type") != "user" or d.get("isMeta") or d.get("isSidechain"):
                    continue
                ts = d.get("timestamp")
                if not ts:
                    continue
                try:
                    t = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(NL)
                except ValueError:
                    continue
                if t.date() != dag:
                    continue
                tekst = tekst_van(d.get("message"))
                if not tekst or not tekst.strip():
                    continue
                berichten.append((t, sessie, d.get("cwd", ""), tekst.strip()))
    berichten.sort(key=lambda b: b[0])
    uniek, gezien = [], set()
    for b in berichten:
        sleutel = (b[1], b[0].strftime("%H:%M"), b[3])
        if sleutel in gezien or b[3].startswith(("[Request interrupted", "<command-", "<local-command")):
            continue
        gezien.add(sleutel)
        uniek.append(b)
    return uniek, titels


def duur_tekst(d):
    m = int(d.total_seconds() // 60)
    return f"{m // 60}:{m % 60:02d}"


def toon_log(blokken, titels, tekens):
    """Een regel per stuk aaneengesloten werk in één chat, met de gaten ertussen."""
    print("| Van | Tot | Duur | Chat | Eerste bericht |\n|---|---|---|---|---|")
    vorige_eind = None
    for blok in blokken:
        if vorige_eind:
            print(f"| {vorige_eind:%H:%M} | {blok[0][0]:%H:%M} | {duur_tekst(blok[0][0] - vorige_eind)} | GAT | |")
        stukken = []
        for b in blok:
            if not stukken or stukken[-1][1] != b[1]:
                stukken.append(b)
        # hele minuten, zodat de regels samen het totaal van het blok geven
        grenzen = [b[0].replace(second=0, microsecond=0) for b in stukken + [blok[-1]]]
        for b, begin, eind in zip(stukken, grenzen, grenzen[1:]):
            kort = " ".join(b[3].split()).replace("|", "/")[:tekens]
            titel = (titels.get(b[1]) or "[geen titel]").replace("|", "/")
            print(f"| {begin:%H:%M} | {eind:%H:%M} | {duur_tekst(eind - begin)} | {titel} ({(b[1] or '')[:8]}) | {kort} |")
        vorige_eind = grenzen[-1]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("dag", help="JJJJ-MM-DD (Nederlandse tijd)")
    p.add_argument("--pauze", type=int, default=30, help="minuten zonder bericht voor een nieuw blok")
    p.add_argument("--tekens", type=int, default=120, help="hoeveel tekens per bericht tonen")
    p.add_argument("--root", default=os.path.expanduser("~/.claude/projects"))
    p.add_argument("--log", action="store_true", help="toon een log met tijden in plaats van alle berichten")
    a = p.parse_args()
    dag = datetime.strptime(a.dag, "%Y-%m-%d").date()

    berichten, titels = lees(dag, a.root)
    if not berichten:
        print(f"Geen berichten gevonden op {dag}.")
        return

    blokken = []
    for b in berichten:
        if blokken and b[0] - blokken[-1][-1][0] <= timedelta(minutes=a.pauze):
            blokken[-1].append(b)
        else:
            blokken.append([b])

    if a.log:
        toon_log(blokken, titels, a.tekens)
        return

    totaal = timedelta()
    print(f"# Chats op {dag} (Nederlandse tijd), pauze-grens {a.pauze} minuten\n")
    for i, blok in enumerate(blokken, 1):
        begin, eind = blok[0][0], blok[-1][0]
        duur = eind - begin
        totaal += duur
        sessies = {s for _, s, _, _ in blok}
        print(f"## Blok {i}: {begin:%H:%M} tot {eind:%H:%M} "
              f"({int(duur.total_seconds() // 60)} min tussen eerste en laatste bericht, "
              f"{len(blok)} berichten)")
        for s in sessies:
            print(f"- chat: {titels.get(s, '[geen titel]')} ({(s or '')[:8]})")
        for t, s, cwd, tekst in blok:
            kort = " ".join(tekst.split())
            if len(kort) > a.tekens:
                kort = kort[: a.tekens] + " ..."
            print(f"  {t:%H:%M}  [{os.path.basename(cwd) or cwd}] {kort}")
        print()
    print(f"Totaal tussen eerste en laatste bericht per blok: {int(totaal.total_seconds() // 60)} min. "
          "Werk vóór het eerste en na het laatste bericht van een blok telt hier niet mee.")


if __name__ == "__main__":
    main()
