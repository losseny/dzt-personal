# KNS-02 De leesroute van DZT Sales

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één leesroute vult alle weergaven van de schil behalve Acquisitie, Klanten en het detail van een kans: bord, forecast, stand, pijplijn, klaar, taken (Vandaag), de aanname van de kans per fase en per bron of hij gelezen is.
- **Stand in v1:** aan zodra de flag `salesapp` aan staat (`salesapp/routes.mjs:39`). `[gecontroleerd]`.
- **Wie:** zie KNS-01. Open, de conceptstapel, het kwartaaldoel en de aanvragen van de website alleen voor de eigenaar (`salesapp/routes.mjs:57-59`, `salesapp/routes.mjs:64`). `schrijven` is alleen waar voor de eigenaar (`salesapp/routes.mjs:70`).
- **Schermen:** alle weergaven van DZT Sales behalve Acquisitie, Klanten en de schermen van een kans of klant (`salesapp/salesapp.js:769-770`).
- **Routes, functie of taak:** `GET /api/salesapp` (`salesapp/routes.mjs:46-78`).
- **Regels:** elke bron loopt via `stil`: een fout wordt null ("niet gelezen") en alleen een code gaat naar het log (`salesapp/routes.mjs:41`). De bronnen worden tegelijk gelezen (`salesapp/routes.mjs:49-62`): `offerte_versie` van de laatste `WINKANS_MAANDEN` (12, `salesapp/kern.mjs:14`), de trechter, de pipeline (`pipeline()` van Opvolgen), `GET /api/opvolgen` en `GET /api/offertes` in het proces, de klantprofielen (`stilleKlanten`), Open, de conceptstapel, het kwartaaldoel en de klantdata. De leads (`openLeads`) en de aanvragen van de website komen daarna (`salesapp/routes.mjs:63-64`). De aanname per fase komt uit `finance.instelling.kansen`, anders `KANS_STANDAARD` (`salesapp/routes.mjs:43`, `salesapp/bord.mjs:12`). Het antwoord noemt per bron of hij gelezen is (`salesapp/routes.mjs:76`); de schil toont onderaan "Niet gelezen: …" (`salesapp/salesapp.js:761-762`). Namen van contactpersonen en klanten voor het bord komen uit de klantdata; nooit een adres (`salesapp/routes.mjs:65-67`).
- **Gegevens:** leest `offerte_versie`, `finance.instelling`; via andere lezers `deal`, `deal_actie`, `deal_opvolging`, `offerte`, `kantoor_lead`, `web_aanvraag`.
- **Toets:** `salesapp/toets.mjs:131`, `salesapp/toets.mjs:181` (zonder kwartaal, concepten en Open voor `sales.gebruiken`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakSalesappRoutes`, `'GET /api/salesapp'`, `stil`, `kansen` | `salesapp/routes.mjs:36`, `salesapp/routes.mjs:46`, `salesapp/routes.mjs:41`, `salesapp/routes.mjs:43` |
| Aanroep met de lezers | `server.mjs:1000-1002` |
