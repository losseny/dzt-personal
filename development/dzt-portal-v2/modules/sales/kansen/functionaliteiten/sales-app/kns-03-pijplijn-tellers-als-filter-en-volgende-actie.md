# KNS-03 Pijplijn: tellers als filter en de volgende actie per kans

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de startweergave Pijplijn (`overzicht`) toont tellers (Actief, Pijplijn, Gewogen, Stil, Bijwerken, Te controleren) die ook filteren. Per open kans staan de klant, de fase, de waarde en rechts de volgende actie. In het filter Bijwerken kan per kans een nieuwe sluiting of Verloren worden gezet.
- **Stand in v1:** aan (achter `salesapp`). `[gecontroleerd]`.
- **Wie:** lezen zie KNS-01; de knoppen in Bijwerken alleen bij `schrijven` (de eigenaar) (`salesapp/salesapp.js:167`).
- **Schermen:** DZT Sales › Pijplijn (`salesapp/salesapp.js:121-177`).
- **Routes, functie of taak:** leest uit `GET /api/salesapp` (KNS-02); Bijwerken schrijft via `POST /api/salesappdeal` (KNS-05).
- **Regels:** de volgende actie is een regel (`volgendeActie`, `salesapp/salesapp.js:107-118`): eerst een geplande vervolgactie op de kans; dan een klaarstaand concept; bij 45 of meer dagen stil "Opvolgmail"; bij 10 of meer "Even checken"; daarna de sluiting, rood als die meer dan 7 dagen voorbij is; anders "Sluiting zetten". De teller Stil staat er alleen als Opvolgen gelezen is (`salesapp/salesapp.js:148`). Te controleren zijn kansen met `twijfel` die niet op Lost staan (`salesapp/salesapp.js:132`). Bijwerken zijn open kansen waarvan de sluiting voorbij of leeg is (`salesapp/salesapp.js:134`). De tegel Gewogen noemt de aanname per fase als een kans geen eigen kans heeft (`salesapp/salesapp.js:137-146`). Zonder Opvolgen staat er een hint met het commando om het aan te zetten (`salesapp/salesapp.js:176`).
- **Gegevens:** geen eigen lezing; zie KNS-02.
- **Toets:** `salesapp/toets.mjs:12` (de volgende actie, los gedraaid tussen de merktekens in `salesapp/salesapp.js:104` en `salesapp/salesapp.js:119`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `overzichtBlok`, `volgendeActie`, `bijwerkRij` | `salesapp/salesapp.js:121`, `salesapp/salesapp.js:107`, `salesapp/salesapp.js:164` |
