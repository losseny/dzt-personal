# KPO-52 Melding: één ticket per versie met elke opmerking en elk besluit

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke opmerking en elk besluit van een klant of linkgast komt als interne notitie bij één ticket per versie, op naam van de eigenaar. Zo komt het in zijn belletje; er gaat niets naar de klant.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker: `opmerking` en `besluit` roepen het aan.
- **Schermen:** het ticket in Werk (niet in deze module).
- **Routes, functie of taak:** `meld` (`webofferte/webofferte.mjs:349-359`); `maakTicket` uit `werk/routes.mjs` (`webofferte/webofferte.mjs:351`).
- **Regels:** bron `klant`, `bronRef = webofferte:<web-id>`, prioriteit 3, op naam van de eigenaar (`webofferte/webofferte.mjs:350-353`). De tekst van de notitie hooguit 8000 tekens (`webofferte/webofferte.mjs:357`). Bij een besluit staan het totaal van de server, de opties, de terugkerende posten, de versiehash en het besluit-id in de notitie (`webofferte/webofferte.mjs:460-462`). De omschrijving van het ticket zegt dat een akkoord de offerte niet verandert (`webofferte/webofferte.mjs:354-356`). Geen mail, geen push (`webofferte/webofferte.mjs:16-18`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`.
- **Toets:** `webofferte/toets.mjs:198`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meld` | `webofferte/webofferte.mjs:349` |
