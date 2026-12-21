# SVC-36 Apparaat koppelen aan klant, project en documentatie

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een apparaat uit de monitoring krijgt een klant, een project en een regel uit de projectdocumentatie als dat eenduidig is. Een nieuw apparaat met een IP in een bekend project komt er vanzelf in de documentatie bij. Wat het team op het ticket van een apparaat zet, onthoudt het apparaat.
- **Stand in v1:** aan, als deel van SVC-35 en SVC-37. `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** de klant, het project en de hardware staan op de kaart in Storingen (SVC-39) en in In het kort (SVC-07).
- **Routes, functie of taak:** `klantBij` (`werk/storing.mjs:82-86`), `projectBij` (`werk/storing.mjs:88-91`), `ipBij` (`werk/storing.mjs:101-106`), `docBij` (`werk/storing.mjs:117-126`), `docNieuw` (`werk/storing.mjs:111-115`), `leerVanTickets` (`werk/storing.mjs:219-228`).
- **Regels:** de klant: precies één actieve klant waarvan de woorden (drie tekens of meer) het begin zijn van woorden in de locatie of andersom; twijfel is leeg (`werk/storing.mjs:78-86`). Het project: alleen als die klant precies één actief project heeft (`werk/storing.mjs:88-91`). Op IP: precies één regel in de documentatie van een actief project van die klant (`werk/storing.mjs:101-106`, `werk/storing.mjs:142-144`). Anders precies één regel op IP, dan op naam of tag (`werk/storing.mjs:117-126`). Geen regel maar wel een IP: een nieuwe regel met stand `check` en de soort uit de naam (camera, server of netwerk) (`werk/storing.mjs:111-115`, `werk/storing.mjs:146`). Een koppeling die er al is, blijft staan (`werk/storing.mjs:138-139`). Het nieuwste ticket van een apparaat met een klant bepaalt klant en project van het apparaat (`werk/storing.mjs:215-228`).
- **Gegevens:** schrijft `apparaat`, `projectdoc`; leest `klant`, `project`, `werkitem`.
- **Toets:** `werk/toets-storing.mjs` (koppeling aan klant, project en documentatie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantBij`, `projectBij`, `koppelLijsten` | `werk/storing.mjs:82`, `werk/storing.mjs:88`, `werk/storing.mjs:93` |
| `ipBij`, `docBij`, `docNieuw`, `leerVanTickets` | `werk/storing.mjs:101`, `werk/storing.mjs:117`, `werk/storing.mjs:111`, `werk/storing.mjs:219` |
