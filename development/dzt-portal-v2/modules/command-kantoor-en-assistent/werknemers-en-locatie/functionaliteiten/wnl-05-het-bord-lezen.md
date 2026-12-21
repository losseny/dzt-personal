# WNL-05 Het bord lezen

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar haalt de sessies op die nu lopen of in het laatste etmaal iets deden, met per sessie de signalen en de volgende stap. Daarbij komt de lijst van achtergrondtaken van vandaag.
- **Stand in v1:** aan (`server.mjs:1073`).
- **Wie:** alleen de eigenaar: het recht `cc.eigenaar` en het e-mailadres gelijk aan `EIGENAAR` (`isFitEigenaar`, `fit/routes.mjs:17`) en niet het agent-account; anders 404 (`werknemers/routes.mjs:93`). Op de host van het portaal staat de route in `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:306`).
- **Schermen:** het scherm Werknemers op het portaal ([WNL-09](wnl-09-het-scherm-werknemers-op-het-portaal.md)).
- **Routes, functie of taak:** `GET /api/werknemers` (`werknemers/routes.mjs:92-99`), opgebouwd in `maakWerknemersRoutes` (`werknemers/routes.mjs:89-101`, `server.mjs:1073`).
- **Regels:**
  - Sessies met de stand `bezig` of `wacht` altijd; andere sessies alleen als `laatst` in de laatste 24 uur ligt (`werknemers/routes.mjs:95-97`).
  - Nieuwste eerst, hooguit 100 rijen (`werknemers/routes.mjs:97`).
  - Per sessie het label van de werkplek (`werknemers/routes.mjs:96`), de signalen `stil` en `te_groot` ([WNL-07](wnl-07-signalen-stil-en-te-groot.md)) en `volgende` ([WNL-06](wnl-06-altijd-een-volgende-stap.md)) (`werknemers/routes.mjs:98`).
  - Het antwoord heeft daarnaast `nu` en `achtergrond` ([WNL-08](wnl-08-achtergrondcollegas-van-vandaag.md)) (`werknemers/routes.mjs:98`).
  - Schrijft niets (`werknemers/routes.mjs:7`).
  - De route kijkt niet naar `ik.lokaal`, anders dan `GET /api/aanwezig` (`werknemers/routes.mjs:93`, `locatie/routes.mjs:21`).
- **Gegevens:** leest `ai_sessie`, `werknemer_werkplek`; leest het serverlog van vandaag.
- **Toets:** `werknemers/toets.mjs:149-154`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/werknemers` | `werknemers/routes.mjs:92` |
| `KOLOMMEN` | `werknemers/routes.mjs:15` |
| De eigenaarscontrole | `fit/routes.mjs:17` |
