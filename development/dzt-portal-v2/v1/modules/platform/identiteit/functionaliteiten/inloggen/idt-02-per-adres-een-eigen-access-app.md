# IDT-02 Per adres een eigen Access-app

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk adres van het portaal keurt de JWT tegen zijn eigen `aud`. Een JWT van het ene adres telt niet op het andere.
- **Stand in v1:** aan; een adres zonder ingestelde `aud` geeft `onbereikbaar` (503) (`server.mjs:428-437`).
- **Wie:** iedereen die via Cloudflare Access binnenkomt.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `maakWie` (`server.mjs:410-440`), ingericht bij de start met de waarden uit `config` (`server.mjs:1767`).
- **Regels:** Het team is vast `dztechnologies` (`server.mjs:411-417`). Per host een eigen controle: `learning.` (`server.mjs:428`), `service.` (`server.mjs:429`), `projecten.` (`server.mjs:430`), `sales.` (`server.mjs:432`), de twee MCP-adressen (`server.mjs:433`, `server.mjs:273-274`) en `portal.` (`server.mjs:434`). `app.` en `uren.` delen een `aud` (`server.mjs:226-228`, `server.mjs:436-438`). Op `mijn.` telt Access nooit (`server.mjs:435`). Elke andere host geeft geen identiteit (`server.mjs:436`). De instellingen heten `aud`, `learning_aud`, `support_aud`, `projecten_aud`, `sales_aud`, `portal_aud` en `urenmcp_aud` in `config` (`server.mjs:1767`).
- **Gegevens:** geen tabel.
- **Toets:** `toets.mjs:2742-2750` (blok wie: lokaal, via de tunnel, een vreemde host, zonder `aud`).
- **Zekerheid:** `[gecontroleerd]`. Welke Access-apps en policies in Cloudflare bestaan is `[onbekend]`: dat staat buiten de code.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakWie` | `server.mjs:410` |
| De hostnamen `PUBLIEK`, `PUBLIEK_OUD`, `LEARNING`, `SUPPORT`, `PROJECTEN`, `SALES`, `PORTAAL`, `URENMCP`, `KLANT` | `server.mjs:226-227`, `server.mjs:231`, `server.mjs:247-248`, `server.mjs:255`, `server.mjs:266`, `server.mjs:273`, `server.mjs:356` |
| De inrichting bij de start | `server.mjs:1767` |
