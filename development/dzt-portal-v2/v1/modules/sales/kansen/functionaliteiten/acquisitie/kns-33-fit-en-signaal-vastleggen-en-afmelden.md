# KNS-33 Fit en signaal van een lead vastleggen, of afmelden

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een lead de fit (match of twijfel) zetten, een signaal vastleggen (soort, datum, directheid, tekst, bron), of de lead afmelden zodat hij nooit meer in de wachtrij komt.
- **Stand in v1:** achter de flag `salesapp` (beginwaarde false, `migraties/1030-salesapp.sql:6-8`; `acquisitie/routes.mjs:27`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar), nooit het agent-account; anders 404 (`acquisitie/routes.mjs:27`). Het scherm toont dan "Acquisitie is alleen voor de eigenaar." (`salesapp/salesapp.js:396`).
- **Schermen:** DZT Sales › Acquisitie, per rij in de wachtrij de chips match en twijfel, de knop Signaal en de knop Afmelden met een tweede tik (`salesapp/salesapp.js:411-436`).
- **Routes, functie of taak:** `POST /api/acquisitie` met `lead { id, … }` (`acquisitie/routes.mjs:64-75`) of `afmelden { id }` (`acquisitie/routes.mjs:76-83`); `keurSignaal` (`acquisitie/kern.mjs:106-122`).
- **Regels:** precies één handeling per verzoek (`acquisitie/routes.mjs:60-61`). De lead moet bestaan in `kantoor_lead` (`acquisitie/routes.mjs:69`, `acquisitie/routes.mjs:78`). Fit match of twijfel; soort uit `SOORTEN`; datum niet in de toekomst; soort en datum samen of samen leeg; tekst tot 300 tekens; bron een https-link; directheid hoog, midden of laag; leeg wist het veld (`acquisitie/kern.mjs:9`, `acquisitie/kern.mjs:106-122`, `migraties/1065-acquisitie.sql:50`). Afmelden zet `afgemeld_op` één keer en haalt de lead uit de wachtrij van de week (`acquisitie/routes.mjs:79-80`). Audit `acquisitie.lead` met de veldnamen, `acquisitie.afgemeld` (`acquisitie/routes.mjs:73`, `acquisitie/routes.mjs:81`). Het scherm vraagt bij Afmelden binnen 4 seconden een tweede tik (`salesapp/salesapp.js:433-434`).
- **Gegevens:** schrijft `acquisitie_lead`, `audit_event`; leest `kantoor_lead`.
- **Toets:** `acquisitie/toets.mjs:96`, `acquisitie/toets.mjs:110`.
- **Zekerheid:** `[gecontroleerd]`. De kolom `grondslag` (`migraties/1065-acquisitie.sql:45`) wordt in de gelezen code niet gezet of getoond.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurSignaal`, `SOORTEN`, `DIRECTHEID` | `acquisitie/kern.mjs:106`, `acquisitie/kern.mjs:9`, `acquisitie/kern.mjs:10` |
| `wachtRij`, `signaalForm` | `salesapp/salesapp.js:423`, `salesapp/salesapp.js:411` |
