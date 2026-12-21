# CMD-36 Een meeting vooraf en na afloop

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vanaf 10 minuten voor een zakelijke afspraak vraagt de kaart "Opnemen of zelf notities?"; de keuze gaat naar de server. Na
  afloop, tot twee uur erna en alleen als er gekozen is, een regel over notities en actiepunten.
- **Stand in v1:** aan. De knoppen Notities en Maak todo's vallen weg zolang `GEEN_CHAT` aan staat (`app.js:7280-7281`); de keuze Ik
  neem op of Zelf notities blijft.
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** bovenaan de momentkaart, behalve in de gym, bij privé, op reis of op een vrije dag (`jedag.js:643-648`).
- **Routes, functie of taak:** `meetingRond` (`jedag.js:322-345`); `POST /api/meeting` (module vandaag-en-dag, `app.js:7295-7298`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-62](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-62-de-opening-per-moment.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:** alleen afspraken met een id en een titel (`jedag.js:331`); vooraf binnen 10 minuten (`jedag.js:332`); na afloop minder dan
  twee uur (`jedag.js:338`). Geen push vooraf (`jedag.js:323-324`). De link naar Teams, Meet of Zoom staat op de meetingkaart
  (`jedag.js:329`, `jedag.js:625`).
- **Gegevens:** de keuze op de server (`m.keuzes`).
- **Toets:** `vandaag/toets-moment.mjs` `[onbekend]` welke blokken precies.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `NOTITIES`, `callLabel`, `meetingRond` | `jedag.js:328-345` |
| Knop keuze | `app.js:7295-7298` |
