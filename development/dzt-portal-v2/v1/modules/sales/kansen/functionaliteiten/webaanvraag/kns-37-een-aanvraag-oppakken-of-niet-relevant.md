# KNS-37 Een aanvraag van de website oppakken of op niet relevant zetten

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de nieuwe aanvragen staan bovenaan Vandaag in Sales met naam, organisatie, e-mail, telefoon, pakket, land en bericht; de eigenaar mailt en zet de aanvraag op Opgepakt of Niet relevant. Een klant of kans maakt hij daarna zelf.
- **Stand in v1:** aan (de weergave achter `salesapp`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, nooit het agent-account (`webaanvraag/aanvraag.mjs:107`; lezen `salesapp/routes.mjs:64`).
- **Schermen:** DZT Sales › Vandaag, groep Aanvragen via neryx.io met de knoppen Mail, Opgepakt en Niet relevant (`salesapp/salesapp.js:300`, `salesapp/salesapp.js:309-314`, `salesapp/salesapp.js:377`).
- **Routes, functie of taak:** lezen: `nieuweAanvragen` (`webaanvraag/aanvraag.mjs:100-101`) binnen `GET /api/salesapp` (`salesapp/routes.mjs:64`, `salesapp/kern.mjs:129-130`); schrijven: `POST /api/webaanvraag { id, stand }` (`webaanvraag/aanvraag.mjs:106-117`).
- **Regels:** alleen aanvragen met stand `nieuw`, nieuwste eerst, hooguit 50 (`webaanvraag/aanvraag.mjs:100-101`). De knop Mail opent `mailto:` naar het adres van de aanvraag (`salesapp/kern.mjs:130`). Stand `opgepakt` of `genegeerd`, alleen vanaf `nieuw`; anders 409 (`webaanvraag/aanvraag.mjs:109-111`). Het belletje van die aanvraag gaat op gelezen; het gebundelde belletje als er geen nieuwe meer open staat (`webaanvraag/aanvraag.mjs:112-114`). De aanvraag zelf blijft staan (`webaanvraag/aanvraag.mjs:105`). Audit `webaanvraag.stand` (`webaanvraag/aanvraag.mjs:115`). De route staat in `SALES_PAD` en in de routes van de eigenaar op het portaal (`server.mjs:256`, `server.mjs:289`).
- **Gegevens:** leest en schrijft `web_aanvraag`; schrijft `inbox`, `audit_event`.
- **Toets:** `webaanvraag/toets.mjs:67`, `webaanvraag/toets.mjs:75`, `webaanvraag/toets.mjs:89` (geen klant of kans vanzelf).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakWebaanvraagRoutes`, `'POST /api/webaanvraag'`, `nieuweAanvragen` | `webaanvraag/aanvraag.mjs:103`, `webaanvraag/aanvraag.mjs:106`, `webaanvraag/aanvraag.mjs:100` |
| `webKnop` | `salesapp/salesapp.js:309` |
