# PRF-22 Wie is waar: een kaart per collega

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een pagina met per collega een kaart: foto, naam, waar hij is (op kantoor, via VPN, bij een klant of in een land), of hij bezet is en wat hij vandaag doet. Wie niet aan het werk is, staat grijs, zonder reden.
- **Stand in v1:** aan; geen flag in de route (`wieiswaar/routes.mjs:102-117`). Op kantoor via de kantoorwifi telt per persoon alleen met zijn eigen vlag (PRF-23). `[gecontroleerd]`.
- **Wie:** de eigen kring: ingelogd, geen agent en een rol die niet in `BUITEN_KRING` staat (`hulp.mjs:13-14`) (`wieiswaar/routes.mjs:103`). Een stagiair ziet van een ander geen klantnaam en geen titels, alleen het aantal (`wieiswaar/routes.mjs:114-116`, `wieiswaar/routes.mjs:87`, `wieiswaar/routes.mjs:96`).
- **Schermen:** het portaal, `#wieiswaar` (`wieIsWaar`, `portaal/portaal.js:1471-1498`; router `portaal/portaal.js:2787`); menu, groep Team (`dzt-schil.js:684`).
- **Routes, functie of taak:** `GET /api/wieiswaar` (`wieiswaar/routes.mjs:102-117`); `kaartVan` (`wieiswaar/routes.mjs:73-97`); gekoppeld in `server.mjs:1030`.
- **Regels:** Het team en de agenda's komen uit `leesTeamVandaag` (`wieiswaar/routes.mjs:105`). Waar staat er alleen in werktijd en niet bij vrij (`wieiswaar/routes.mjs:83`); de eerste die past: een land als een zakelijke afspraak van vandaag op een echte plek in het buitenland is (`landUit` leest het laatste deel van de plek uit een vaste lijst, `wieiswaar/routes.mjs:38-52`, `wieiswaar/routes.mjs:84-86`); bij een klant als zo'n afspraak nu loopt, met de klantnaam uit `klantVan` of zonder naam (`wieiswaar/routes.mjs:76`, `wieiswaar/routes.mjs:85-87`); op kantoor bij de eigen stand `kantoor` of bij de kantoorwifi van vandaag met zijn vlag aan (`wieiswaar/routes.mjs:79`, `wieiswaar/routes.mjs:88`); via VPN als de bron dat vandaag zei (`wieiswaar/routes.mjs:80`, `wieiswaar/routes.mjs:89`). Bezet: een afspraak met een tijd die nu loopt en niet zakelijk is; alleen het tijdvak, alleen in werktijd (`wieiswaar/routes.mjs:56-64`, `wieiswaar/routes.mjs:91`). Vrij: goedgekeurd verlof van vandaag, de eigen stand `vrij` of een afwezigheid van Google die nu loopt (`wieiswaar/routes.mjs:65-66`, `wieiswaar/routes.mjs:78`). Aan het werk: niet vrij en in werktijd op kantoor of via VPN, of een klantafspraak vandaag, of uren geschreven vandaag (`wieiswaar/routes.mjs:92-93`). Grijs: niet aan het werk en niet bezet (`wieiswaar/routes.mjs:95`). Vandaag: het open werk van de persoon dat `groep` onder `nu` zet; het aantal en hooguit 5 titels met een link (`wieiswaar/routes.mjs:29`, `wieiswaar/routes.mjs:94`, `wieiswaar/routes.mjs:96`). De klantenlijst is `klant` zonder demo (`wieiswaar/routes.mjs:111`). De route schrijft niets. Het scherm haalt de foto's uit `GET /api/profielen`, ververst elke minuut zolang het open staat en heeft de knop Op kantoor van PRF-20 (`portaal/portaal.js:1473`, `portaal/portaal.js:1487-1497`). Het pad staat in `PORTAAL_PAD` (`server.mjs:267`).
- **Gegevens:** leest `wieiswaar_stand`, `feature_flag`, `uur`, `klant`, `gebruiker`, `aanwezig_zelf`, `locatie_aanwezig`, `locatie_beleid`; via andere modules het open werk en het verlof; buiten de database de agenda van elke collega.
- **Toets:** `wieiswaar/toets.mjs:7-90`, `wieiswaar/toets.mjs:120-135`.
- **Zekerheid:** `[gecontroleerd]`; `leesOpenWerk`, `werkHref`, `groep`, `metVerlof`, `klantVan` en `fysiekePlek` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/wieiswaar'`, `kaartVan` | `wieiswaar/routes.mjs:102`, `wieiswaar/routes.mjs:73` |
| `landUit`, `LANDEN`, `bezetUit`, `vrijNu` | `wieiswaar/routes.mjs:47`, `wieiswaar/routes.mjs:38`, `wieiswaar/routes.mjs:59`, `wieiswaar/routes.mjs:65` |
| `wieIsWaar`, `WAAR` | `portaal/portaal.js:1471`, `portaal/portaal.js:1470` |
