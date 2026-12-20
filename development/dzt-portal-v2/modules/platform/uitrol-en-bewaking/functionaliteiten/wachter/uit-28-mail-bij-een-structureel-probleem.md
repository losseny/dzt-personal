# UIT-28 Mail bij een structureel probleem

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** was er op meerdere dagen van de laatste week een probleem, dan stuurt de wachter hooguit eens per week een mail met het patroon: per dag de soorten en aantallen, de mediaan van de antwoordtijden, het minst vrije geheugen, hoe vaak er programma's gesloten zijn en welke programma's het vaakst bovenaan stonden.
- **Stand in v1:** aan, onder de schakelaar van de mail (UIT-31).
- **Wie:** dezelfde vaste ontvanger als UIT-27.
- **Schermen:** geen scherm; een mail.
- **Routes, functie of taak:** geen route; `structureel` (`wachter.mjs:152-167`); het blok in `ronde` (`wachter.mjs:434-439`).
- **Regels:**
  - Eén keer per dag bekeken, buiten de stille uren en alleen als er die dag minder dan 4 mails zijn (`wachter.mjs:435-436`).
  - Voorwaarde: op 3 of meer dagen van de laatste 7 dagen minstens één meting met een soort (`wachter.mjs:42`, `wachter.mjs:154-157`).
  - De vorige structurele mail moet minstens 7 dagen oud zijn (`wachter.mjs:153`).
  - De zwaarste programma's: de 6 die het vaakst in `top` stonden, met het gemiddelde geheugen (`wachter.mjs:159-164`).
  - De mail bevat een vaste adviestekst (`wachter.mjs:228`, `wachter.mjs:237`).
- **Gegevens:** geen tabellen; `logs/wachter-meting.jsonl`, `logs/wachter-stand.json` (`structureel`, `structDag`).
- **Toets:** `wachter-toets.mjs:45`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `structureel` | `wachter.mjs:152` |
| Het blok in `ronde` | `wachter.mjs:434-444` |
