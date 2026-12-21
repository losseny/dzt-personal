# CAR-30 Het scherm /carerapport

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eigen pagina voor de Care-rapporten: zonder hash de lijst (met bovenaan de welkomstmails voor nieuwe Care-klanten en voor de eigenaar "Zelf een rapport maken"), met `#<id>` het rapport.
- **Stand in v1:** aan (`server.mjs:1229`). `[gecontroleerd]`.
- **Wie:** de pagina wordt geserveerd; de routes sluiten af (CAR-21). Op de host van het portaal staan `/carerapport`, `/carerapport.js`, `/api/carerapporten` en `/api/carecontract` in de lijsten voor iedereen (`server.mjs:267-268`). `/api/carerapporten` staat niet in `STAGIAIR_ROUTES` (`server.mjs:327-337`).
- **Schermen:** `/carerapport` (`care/rapport.html`) met `/carerapport.js` (`care/rapport-scherm.js`); `h`, `vul`, `toast` en `api` komen uit `/dzt-schil.js` (`care/rapport-scherm.js:4`, `care/rapport.html:5`).
- **Routes, functie of taak:** de statische paden (`server.mjs:1229`); `lijst` (`care/rapport-scherm.js:43-69`), `rapport` (`care/rapport-scherm.js:89-161`), `toon` (`care/rapport-scherm.js:179-183`).
- **Regels:** een id in de hash opent het rapport, anders de lijst (`care/rapport-scherm.js:180-181`). Een 404 geeft "bestaat niet, of niet aan jou toegewezen"; een fout vanaf 500 een vraag om het later te proberen (`care/rapport-scherm.js:181-182`). Wisselen met niet bewaarde wijzigingen vraagt eerst bevestiging (`care/rapport-scherm.js:184-190`). De knoppenbalk staat vast onderaan (`care/rapport.html:28-29`).
- **Gegevens:** via de routes.
- **Toets:** geen toets van het scherm in een browser gevonden `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Statische paden, `PORTAAL_PAD`, `PORTAAL_SCHIL` | `server.mjs:1229`, `server.mjs:267`, `server.mjs:268` |
| `lijst`, `rapport`, `toon` | `care/rapport-scherm.js:43`, `care/rapport-scherm.js:89`, `care/rapport-scherm.js:179` |
