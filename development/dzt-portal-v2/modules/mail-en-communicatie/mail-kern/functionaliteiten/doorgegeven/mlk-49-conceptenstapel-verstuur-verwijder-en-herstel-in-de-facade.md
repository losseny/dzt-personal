# MLK-49 Conceptenstapel, Verstuur, Verwijder en Herstel in de facade

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de conceptenstapel (alle open Gmail-concepten en de voorstellen), oude systeemconcepten, het zoeken van het Gmail-concept bij een gesprek, verbergen en tonen, herschrijven en bewaren en de drie knoppen Verstuur, Verwijder en Herstel. De logica staat in `mail/stapel.mjs`, `mail/verstuur.mjs` en `mail/verwijder.mjs` (module mail-weging-en-concepten). Hier alleen wat de facade zelf doet.
- **Stand in v1:** aan voor de routes. `[gecontroleerd]` voor de facade.
- **Wie:** Verstuur en Verwijder vragen niet lokaal, een Access-sessie, de eigenaar en zijn eigen toestemming; Verwijder ook de kluis (`mail/routes.mjs:788-791`). Oude systeemconcepten alleen de eigenaar (`mail/routes.mjs:798`).
- **Schermen:** Command `#concepten` (module mail-weging-en-concepten); het losse venster gebruikt de stapel en Verstuur (MLK-47).
- **Routes, functie of taak:** `GET /api/v1/concepten?teller=` (`mail/routes.mjs:777-795`); `GET /api/v1/concepten/oud` (`mail/routes.mjs:797-801`); `GET /api/v1/concepten/zoek?id=` (`mail/routes.mjs:804-819`); `POST /api/v1/concepten/verberg` en `POST /api/v1/concepten/toon` (`mail/routes.mjs:820-823`); `POST /api/v1/concepten/herschrijf` en `POST /api/v1/concepten/bewaar` (`mail/routes.mjs:824-830`); `POST /api/v1/concepten/:id/verstuur` (`mail/routes.mjs:543-552`); `POST /api/v1/concepten/:id/verwijder` en `POST /api/v1/concepten/:id/herstel` (`mail/routes.mjs:554-562`).
- **Regels:** de voorstellen worden eerst gelezen en blijven zichtbaar bij een Gmail-fout (`mail/routes.mjs:778-787`). Het concept-id in het pad: letters, cijfers, `_` en `-`, hooguit 200 (`mail/routes.mjs:543`, `mail/routes.mjs:554`). Elke weigering krijgt een vaste status en een uitleg uit `VERSTUUR_REDEN` of `VERWIJDER_REDEN` (`mail/routes.mjs:88-126`, `mail/routes.mjs:548-550`, `mail/routes.mjs:559-560`). Een onverwachte fout wordt `gmail_fout` met alleen de code in het log (`mail/routes.mjs:127-129`, `mail/routes.mjs:547`, `mail/routes.mjs:558`). Verstuur, Verwijder en Herstel vragen een `Idempotency-Key` (`mail/routes.mjs:546`, `mail/routes.mjs:557`). De plafonds komen uit `DAG_PLAFOND` (40, `mail/verstuur.mjs:35`, `mail/verwijder.mjs:34`).
- **Gegevens:** `mail_drafts`, `mail_threads` (via de logica in de andere module).
- **Toets:** `mail/toets.mjs:3140` (Concepten-stapel).
- **Zekerheid:** `[gecontroleerd]` voor wat in `mail/routes.mjs` staat.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VERSTUUR_REDEN`, `VERWIJDER_REDEN`, `foutCode`, `logFout` | `mail/routes.mjs:88`, `mail/routes.mjs:108`, `mail/routes.mjs:128`, `mail/routes.mjs:129` |
| De stapelroutes, Verstuur, Verwijder en Herstel | `mail/routes.mjs:777`, `mail/routes.mjs:543`, `mail/routes.mjs:554` |
