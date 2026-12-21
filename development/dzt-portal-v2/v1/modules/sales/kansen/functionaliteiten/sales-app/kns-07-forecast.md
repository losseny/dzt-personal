# KNS-07 Forecast per maand van verwachte sluiting

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de open kansen per maand van verwachte sluiting met aantal, waarde en gewogen waarde; kansen zonder sluiting apart; een maand voor de huidige heet verlopen.
- **Stand in v1:** aan (achter `salesapp`). `[gecontroleerd]`.
- **Wie:** zie KNS-01.
- **Schermen:** DZT Sales › Forecast (`salesapp/salesapp.js:238-257`); de gewogen totaalwaarde ook als tegel in Stand (`salesapp/salesapp.js:275`).
- **Routes, functie of taak:** `forecast` (`salesapp/bord.mjs:56-75`) binnen `GET /api/salesapp` (`salesapp/routes.mjs:71`).
- **Regels:** alleen de groep Pijplijn telt (`salesapp/bord.mjs:57`). De maand is de eerste zeven tekens van de sluiting (`salesapp/bord.mjs:61`); verlopen = een maand voor de maand van vandaag (`salesapp/bord.mjs:67-69`). Elk getal heeft een bron (`salesapp/bord.mjs:69-74`). Een maand klapt open tot de lijst van kansen (`salesapp/salesapp.js:243-251`).
- **Gegevens:** zie KNS-02.
- **Toets:** `salesapp/toets.mjs:31` (het blok kern).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `forecast`, `forecastBlok` | `salesapp/bord.mjs:56`, `salesapp/salesapp.js:238` |
