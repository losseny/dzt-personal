# SRV-01 Het proces starten

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het opstartblok van `server.mjs`. Het keurt de plek waar het draait, migreert de database, zorgt dat het account van de eigenaar bestaat, opent de pool, leest `config.json` en de geheimen, bouwt de server met `maakServer` en luistert op `127.0.0.1` poort 8096.
- **Stand in v1:** aan. Het blok loopt alleen als het proces is gestart met `server.mjs` of `herstart.mjs` als eerste argument (`server.mjs:1694`); wie het bestand importeert (de toetsen) krijgt alleen de exports.
- **Wie:** geen gebruiker; het proces zelf. Gestart met `npm run start` (`package.json:11`) of via `herstart.mjs` (module uitrol-en-bewaking).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** het blok `if (process.argv[1]?.endsWith('server.mjs') || …)` (`server.mjs:1694-2411`).
- **Regels:**
  - Eerst `eisProductie` uit `productieslot.mjs` (`server.mjs:1695-1696`).
  - De prioriteit van het proces gaat naar boven normaal; lukt dat niet, dan blijft hij normaal (`server.mjs:1697-1699`).
  - Migreren gebeurt met de rol `eigenaar`, draaien met de rol `runtime` (`server.mjs:1700-1707`). Toegepaste migraties komen met hun naam in het log (`server.mjs:1703`).
  - Het account van de eigenaar wordt ingevoegd met de rol `admin` als het nog niet bestaat (`server.mjs:1705`; e-mailadres en naam staan hard in de code, namen niet overgenomen).
  - De pool van de app wordt geopend met `max: 15` (`server.mjs:1707`).
  - `config.json` is optioneel; zonder bestand is de configuratie leeg (`server.mjs:1710`). Gelezen sleutels: `aud`, `learning_aud`, `support_aud`, `projecten_aud`, `sales_aud`, `portal_aud`, `urenmcp_aud`, `support_mailbox`, `voordeur` (`server.mjs:1765-1767`, `server.mjs:1796`).
  - Geheimen die het blok zelf leest via `leesGeheim`: `linear-lezen`, `notion-cc`, `vapid`, `notion-lezen`, `google-web`, `mcp-agent`, `harvest-token`, `harvest-account`, `smtp-relay` (`server.mjs:1716-1761`). Alleen de namen; de waarden staan in de geheimenstore (module geheimen-en-koppelingen).
  - De server luistert op `127.0.0.1` en poort `POORT` (8096) en roept daarna `voorladen` aan (`server.mjs:223`, `server.mjs:1792`, `server.mjs:1678`).
  - `keepAliveTimeout` is 95.000 ms en `headersTimeout` 100.000 ms (`server.mjs:1776`).
  - Een `unhandledRejection` komt in het log met alleen de code of soort en de eerste eigen regel uit de stack (`server.mjs:1712`).
  - Een deel van de achtergrondtaken start alleen als `UREN_PG` niet is gezet (`server.mjs:2262`).
- **Gegevens:** schrijft `schema_migratie` (via `migreer`) en `gebruiker`; leest `feature_flag` (`ketens.postgres`, `server.mjs:1735`).
- **Toets:** geen toets van het opstartblok gevonden; `toets.mjs:163` bouwt de server met `maakServer` en eigen nepdiensten. `productieslot-toets.mjs` hoort bij module uitrol-en-bewaking.
- **Zekerheid:** `[gecontroleerd]`. Niet gelezen: wat `eisProductie`, `maakAchtergrond`, `laadLeveranciers` en de fabrieken van andere modules zelf doen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Opstartblok | `server.mjs:1694` |
| `openDb`, `migreer` | `db.mjs:16`, `db.mjs:91` |
| `maakServer(...)` aanroep met alle diensten | `server.mjs:1765-1768` |
| `app.listen` | `server.mjs:1792` |
| `POORT` | `server.mjs:223` |
