# WNL-03 Het portaal ontvangt een sein

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server neemt een sein van de hook aan, keurt het en werkt de stand van die ene sessie bij.
- **Stand in v1:** achter de flag `werknemers`, beginwaarde true (`migraties/1293-werknemers.sql:38-39`). Met de flag uit valt het verzoek door alsof de route niet bestaat (`werknemers/routes.mjs:26`).
- **Wie:** geen persoon: een werkplek met een geldige, actieve sleutel (`werknemers/routes.mjs:21-30`). De route staat vóór de identiteit (`server.mjs:1439-1441`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /api/werknemers/sein` (`server.mjs:1441-1444`); `maakSein` met `werkplek` en `zet` (`werknemers/routes.mjs:17-52`); de keuring `keurSein` (`werknemers/kern.mjs:43-63`).
- **Regels:**
  - De kop `x-dzt-werkplek` moet precies 43 tekens uit `A-Z a-z 0-9 _ -` zijn; anders geen databasevraag (`werknemers/routes.mjs:22-23`).
  - Eén databasevraag leest de flag `werknemers` en zoekt de werkplek met deze SHA-256 die `actief` is; een fout in die vraag telt als geen sleutel (`werknemers/routes.mjs:24-25`).
  - Zonder werkplek of met de flag uit geeft `werkplek` null en gaat het verzoek verder door de gewone stroom (`werknemers/routes.mjs:26`, `server.mjs:1442-1443`). Volgens het commentaar en de toets is het antwoord dan dat van een route die niet bestaat (`werknemers/routes.mjs:4-6`, `werknemers/toets.mjs:125`).
  - Rem: hooguit 600 seinen per werkplek per uur; daarboven 429 (`werknemers/kern.mjs:14`, `werknemers/routes.mjs:27-29`). De teller staat in het geheugen van het proces (`werknemers/routes.mjs:18`).
  - `csrf(req)` en een lichaam van hooguit 16384 bytes (`server.mjs:1443`).
  - Keuring (`werknemers/kern.mjs:43-63`): alleen de velden `sessie`, `soort`, `titel`, `computer`, `map`, `branch`, `link`, `plan` en `afsluiting`, elk ander veld geeft 400 (`werknemers/kern.mjs:45-46`); `sessie` 8 tot 64 tekens uit `A-Z a-z 0-9 _ -` (`werknemers/kern.mjs:47`); `soort` uit `SOORTEN` (`werknemers/kern.mjs:9`, `werknemers/kern.mjs:48`); `titel` tot 120, `computer` tot 40, `map` en `branch` tot 80 tekens (`werknemers/kern.mjs:49-50`); `link` alleen als `session_` met 8 tot 64 tekens (`werknemers/kern.mjs:51`); `plan` alleen bij de soort `plan` en `afsluiting` alleen bij de soort `afsluiting` (`werknemers/kern.mjs:52-53`).
  - Het plan: een object; `items` hooguit 30, elk met `status` `pending`, `in_progress` of `completed` en `content` tot 200 tekens; `advance` alleen true; `done` een lijst van hooguit 30 stapnummers; stapnummers 1 tot 50; niet leeg (`werknemers/kern.mjs:15`, `werknemers/kern.mjs:24-40`).
  - De afsluiting: alleen `recap` (tot 600), `ask` (tot 200) en `knoppen` (hooguit 3, elk tot 40 tekens) (`werknemers/kern.mjs:55-61`).
  - Schrijven in één transactie: de rij lezen met `FOR UPDATE`, de nieuwe stand uitrekenen (zie [WNL-04](wnl-04-de-stand-van-een-sessie-volgen.md)), de rij schrijven en een rij in `ai_gebeurtenis` met alleen de soort en de tijd (`werknemers/routes.mjs:34-48`).
  - Een sessie hoort bij de werkplek die hem als eerste meldde; een andere werkplek krijgt 404 (`werknemers/routes.mjs:38`).
  - Antwoord 204 zonder lichaam (`server.mjs:1443`). Geen bon en geen audit (`werknemers/routes.mjs:6`, `server.mjs:1440`; toets `werknemers/toets.mjs:147`).
  - Op de hosts van Learning, Uren, Support, Sales en het klantportaal geeft de server al eerder 404 voor dit pad (`server.mjs:1333`, `server.mjs:1336`, `server.mjs:1339`, `server.mjs:1342`, `server.mjs:1348`). Op de host van het portaal laat de hostcontrole elk pad onder `/api/` door (`server.mjs:1258`, `server.mjs:1404`).
- **Gegevens:** leest `feature_flag`, `werknemer_werkplek`; leest en schrijft `ai_sessie`; schrijft `ai_gebeurtenis`.
- **Toets:** `werknemers/toets.mjs:13-44` (keuring en stand), `werknemers/toets.mjs:125-147` (de route).
- **Zekerheid:** `[gecontroleerd]`. Hoe de gewone stroom een niet-aangemeld verzoek beantwoordt is niet in `server.mjs` nagelopen; dat komt uit het commentaar en de toets.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De ingang vóór de identiteit | `server.mjs:1439-1444` |
| `maakSein`, `werkplek`, `zet` | `werknemers/routes.mjs:17`, `werknemers/routes.mjs:21`, `werknemers/routes.mjs:33` |
| `keurSein`, `keurPlan`, `keurTaak` | `werknemers/kern.mjs:43`, `werknemers/kern.mjs:31`, `werknemers/kern.mjs:24` |
| De opbouw van `werknemerSein` | `server.mjs:1085` |
