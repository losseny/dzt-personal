# MLW-36 Verwijder: één Gmail-concept weggooien op de eigen klik

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar verwijdert één concept uit Gmail. Na bevestiging en tien seconden Ongedaan bewaart de server eerst een versleutelde kopie voor dertig dagen, gooit dan met één aanroep het concept weg en leest terug of het weg is.
- **Stand in v1:** aan (`mail/routes.mjs:554-562`). Dit is het enige bestand met een Gmail-aanroep die iets weggooit, alleen één concept; `toets.mjs` bewaakt dat (`mail/verwijder.mjs:6-9`, `toets.mjs:1820-1832`). `[gecontroleerd]`.
- **Wie:** dezelfde sloten als Verstuur: Access, de eigenaar, niet lokaal, de toestemming `verstuur` (`mail/verwijder.mjs:72`, `mail/verwijder.mjs:86`); daarnaast de kluis (`mail/verwijder.mjs:87`).
- **Schermen:** Command, Verwijder in de stapel (`app.js:4897`); het portaal (`portaal/portaal.js:2007`) en het blok Oude systeemconcepten (`portaal/portaal.js:2192`).
- **Routes, functie of taak:** `POST /api/v1/concepten/:id/verwijder` (`mail/routes.mjs:554-562`); `verwijder` (`mail/verwijder.mjs:78-123`), `maakVerwijderaar` (`mail/verwijder.mjs:42-64`, gemaakt in `server.mjs:1727`), `maakKluis` (`mail/verwijder.mjs:67`, `mail/routes.mjs:148`).
- **Regels:** invoer zoals Verstuur (`mail/verwijder.mjs:81`); idempotent per sleutel; een al verwijderd concept geeft `verwijderd` zonder aanroep (`mail/verwijder.mjs:82-85`); vers gelezen en de hash gelijk (`mail/verwijder.mjs:88-91`); de ruwe MIME moet hetzelfde bericht zijn en hooguit 50.000.000 tekens (`mail/verwijder.mjs:38`, `mail/verwijder.mjs:92-95`). Onder één slot per persoon: één keer per concept, hooguit `DAG_PLAFOND` (40) per dag, dan de rij met de versleutelde kopie en kop (aan, aantal, onderwerp) en `wis_na` over `BEWAAR_DAGEN` (30) dagen (`mail/verwijder.mjs:34-35`, `mail/verwijder.mjs:96-111`). Eén DELETE; teruglezen: 404 is `verwijderd`, bestaat hij nog dan `mislukt` en gaat de kopie weg; lukt teruglezen niet, dan `onbekend` en blijft de kopie (`mail/verwijder.mjs:112-120`). De kopie komt nooit in een log (`mail/verwijder.mjs:19`, `mail/verwijder.mjs:26`).
- **Gegevens:** schrijft `mail_concept_verwijderd` (`migraties/137-mail-concept-verwijderd.sql:6-28`).
- **Toets:** `mail/toets.mjs:3340-3412` (4b. Verwijder en Herstel); `toets.mjs:1820-1832`.
- **Zekerheid:** `[gecontroleerd]`. De versleuteling (`mail/gmail/crypto.mjs`) is beschreven in mail-kern.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verwijder`, `maakVerwijderaar`, `maakKluis`, `wieOk` | `mail/verwijder.mjs:78`, `mail/verwijder.mjs:42`, `mail/verwijder.mjs:67`, `mail/verwijder.mjs:72` |
| De route en `VERWIJDER_REDEN` | `mail/routes.mjs:554`, `mail/routes.mjs:108` |
