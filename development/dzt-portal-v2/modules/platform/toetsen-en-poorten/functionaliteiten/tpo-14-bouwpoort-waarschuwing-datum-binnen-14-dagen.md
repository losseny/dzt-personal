# TPO-14 Bouwpoort: waarschuwing bij een vaste datum binnen 14 dagen

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de bouwpoort meldt welke vaste datums in toetsen vandaag of binnen 14 dagen vallen. Het is een waarschuwing; de poort wordt er niet rood van.
- **Stand in v1:** aan.
- **Wie:** wie de keten of `node bouwpoort.mjs` draait.
- **Schermen:** geen scherm; een regel op de opdrachtregel.
- **Routes, functie of taak:** geen route; `bouwpoort.mjs:80-84`.
- **Regels:**
  - Vandaag is de datum in de tijdzone `Europe/Amsterdam`; de grens is vandaag plus 14 dagen (`bouwpoort.mjs:81-82`).
  - Meegeteld worden de datums uit dezelfde telling als [TPO-13](tpo-13-bouwpoort-vaste-datums-in-toetsen.md) die op of na vandaag en op of voor de grens liggen (`bouwpoort.mjs:83`). Regels met `klok-ok` tellen dus niet mee.
  - De melding begint met `bouwpoort let op:` en noemt het aantal en hooguit zes vindplaatsen als `bestand:regel datum` (`bouwpoort.mjs:84`).
  - De waarschuwing komt niet in de lijst van fouten (`bouwpoort.mjs:84-85`).
- **Gegevens:** dezelfde als TPO-13.
- **Toets:** geen toets gevonden voor de waarschuwing.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vandaag`, `grens`, `bijna` | `bouwpoort.mjs:81-84` |
