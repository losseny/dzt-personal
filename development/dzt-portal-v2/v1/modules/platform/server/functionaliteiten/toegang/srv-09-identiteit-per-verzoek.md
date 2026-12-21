# SRV-09 De identiteit van een verzoek bepalen

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elk verzoek stelt de server vast wie het doet: de eigen sessie van de Google-login, een Access-JWT van het adres, een lokaal verzoek, de koppeling (agent) of de klantlogin.
- **Stand in v1:** aan.
- **Wie:** geldt voor elk verzoek dat niet eerder is afgehandeld (SRV-04, SRV-15).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakWie` (`server.mjs:410-440`) en de keuze van de bron in de afhandeling (`server.mjs:1483-1486`). De controle van de JWT zelf staat in `access.mjs` (module identiteit).
- **Regels:**
  - Per adres een eigen Access-controle met een eigen AUD: `aud`, `learning_aud`, `support_aud`, `projecten_aud`, `sales_aud`, `portal_aud`, `urenmcp_aud` (`server.mjs:410-417`). Een JWT van het ene adres telt niet op het andere (`server.mjs:427-434`).
  - Ontbreekt de AUD voor een adres, dan is het antwoord `onbereikbaar` (503 in de afhandeling) (`server.mjs:428-437`, `server.mjs:1496`).
  - Lokaal: de host is `127.0.0.1:8096` of `localhost:8096` en geen van de koppen `cf-connecting-ip`, `cf-ray`, `cdn-loop`, `cf-access-jwt-assertion` is aanwezig. Dan is het verzoek van de eigenaar (`server.mjs:323`, `server.mjs:367`, `server.mjs:426`).
  - De koppeling: de kop `x-dzt-agent` met het geheim, alleen lokaal en zonder Cloudflare-koppen, vergeleken met `timingSafeEqual` op een sha256. Een verkeerde of lege waarde geeft `email: null` en valt niet terug op lokaal (`server.mjs:376`, `server.mjs:418-425`).
  - Op `KLANT` geeft `maakWie` nooit een identiteit; daar telt alleen de klantlogin (`server.mjs:435`, `server.mjs:1485`).
  - Een onbekende host geeft `email: null` (`server.mjs:436`).
  - Volgorde in de afhandeling: op `KLANT` de klantsessie; elders eerst de Google-sessie, behalve op Learning, Werk, Sales en het portaal, daarna `wie(req)` (`server.mjs:1485-1486`).
  - Voor Verstuur, Verwijder, Herstel, `/api/v1/concepten`, `/api/dagtitels` en `/api/codexpublicatie` telt bij een Google-sessie daarnaast een geldige Access-JWT van dezelfde persoon op hetzelfde verzoek; de uitkomst komt in `ik.access` (`server.mjs:1594-1595`).
- **Gegevens:** geen tabellen in `maakWie`; de sessies horen bij module identiteit.
- **Toets:** `toets.mjs:2742-2750` (`maakWie`), `toets.mjs:226-235` (Access issuer en subject).
- **Zekerheid:** `[gecontroleerd]` voor `server.mjs`. `access.mjs`, `google-login.mjs` en `klantportaal/login.mjs` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakWie` | `server.mjs:410` |
| `LOKAAL`, `CF_KOPPEN`, `AGENT_KOP` | `server.mjs:323`, `server.mjs:367`, `server.mjs:376` |
| Keuze van de bron | `server.mjs:1485-1486` |
| Extra Access-eis bij een Google-sessie | `server.mjs:1595` |
