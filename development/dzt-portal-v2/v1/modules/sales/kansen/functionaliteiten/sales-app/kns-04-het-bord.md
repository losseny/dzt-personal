# KNS-04 Het bord: kansen in groepen

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kansen in drie groepen (Pijplijn, Gewonnen, Verloren) met per rij kans, eigenaar, contact, fase, kans in procenten, waarde, sluiting en stand; per groep het aantal, de waarde en (bij Pijplijn) de gewogen waarde.
- **Stand in v1:** aan (achter `salesapp`). `[gecontroleerd]`.
- **Wie:** lezen zie KNS-01; wijzigen in de cel alleen de eigenaar (KNS-05).
- **Schermen:** DZT Sales › Bord (`salesapp/salesapp.js:206-211`), via de lade, de zijbalk of de link boven de Pijplijn (`salesapp/salesapp.js:174`).
- **Routes, functie of taak:** `bord` (`salesapp/bord.mjs:29-53`) binnen `GET /api/salesapp` (`salesapp/routes.mjs:68`).
- **Regels:** de kans van een rij is 100 bij Closed, 0 bij Lost, anders de eigen kans van de kans of de aanname per fase, met de bron erbij (`kansVan`, `salesapp/bord.mjs:17-23`). Gewogen = waarde × kans / 100, afgerond (`salesapp/bord.mjs:37`). Pijplijn sorteert op fase, prioriteit, waarde en naam; Gewonnen en Verloren op het laatste contact of de verzenddatum (`salesapp/bord.mjs:43-47`). Verloren is standaard ingeklapt (`salesapp/bord.mjs:52`). De klant komt uit de kans, anders uit Opvolgen, anders uit de Notion-klanten van de klantdata (`salesapp/bord.mjs:35`). De stand toont dagen stil, anders het laatste contact, anders de verzenddatum, met de gekoppelde offerte en een klaarstaand opvolgconcept (`salesapp/salesapp.js:182`, `salesapp/salesapp.js:193`). Zonder schrijfrecht staat er "Wijzigen kan alleen de eigenaar." (`salesapp/salesapp.js:208`).
- **Gegevens:** zie KNS-02.
- **Toets:** `salesapp/toets.mjs:31` (het blok kern, waaronder `bord` en `kansVan`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bord`, `kansVan`, `KANS_STANDAARD` | `salesapp/bord.mjs:29`, `salesapp/bord.mjs:17`, `salesapp/bord.mjs:12` |
| `bordBlok`, `groepBlok`, `dealRij` | `salesapp/salesapp.js:206`, `salesapp/salesapp.js:195`, `salesapp/salesapp.js:181` |
