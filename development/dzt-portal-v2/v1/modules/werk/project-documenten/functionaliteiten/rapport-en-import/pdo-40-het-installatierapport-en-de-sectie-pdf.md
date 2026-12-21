# PDO-40 Het installatierapport en de sectie-PDF

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de documentatie van een project als PDF in de huisstijl: tellers per stand, een tabel per soort of eigen groep, een blok per apparaat met instructie of foto's; met de plekken aan komt er een deel Plekken bij. Ook één sectie los: de plekken, één soort of één groep. Nooit logins, wachtwoorden of de toegang op afstand.
- **Stand in v1:** aan. De route `GET /api/projectdocrapport/:id` staat in `oplevering/oplevering.mjs` (module Project-uitvoering) (`oplevering/oplevering.mjs:321-331`, `werk/projectdoc.mjs:769`); deze module levert `installatieVan` (`werk/projectdoc.mjs:777-802`) en `rapportHtml` en `installatieDeel` (`werk/projectdoc-rapport.mjs:110-147`). Bij een project met de oplevering aan krijgt het team zonder sectie het opleverrapport (`oplevering/oplevering.mjs:324-326`). `[gecontroleerd]`.
- **Wie:** het team (`werk.gebruiken`) of de partner van het project (`oplevering/oplevering.mjs:322-323`).
- **Schermen:** Werk `#doc/<project>`: knop "Rapport (PDF)" (`werk/scherm.js:2382`, `werk/scherm.js:2440`) en een knop PDF per sectie (`sectiePdf`, `werk/scherm.js:2388`, `werk/scherm.js:2398`, `werk/scherm.js:2418`).
- **Routes, functie of taak:** `GET /api/projectdocrapport/:id` en `?sectie=plekken|soort:<soort>|groep:<naam>` (`oplevering/oplevering.mjs:321`); `installatieVan`, `rapportHtml`, `installatieDeel`, `plekkenDeel`.
- **Regels:** `installatieVan` leest geen login, wachtwoord, notitie of link en laat soort `toegang` weg (`werk/projectdoc.mjs:778-779`). Met de vlag `projectdoc.punten` komen de plekken mee (`werk/projectdoc.mjs:781`). Een sectie filtert op soort zonder groep of op groep; een onbekende sectie 400, de plekken zonder vlag 404 (`werk/projectdoc.mjs:782-787`). Hooguit `MAX_RAPPORT` (60.000.000 bytes) aan foto's, anders 413 (`werk/projectdoc.mjs:24`, `werk/projectdoc.mjs:788-790`). Modelfoto's alleen bij apparaten met instructie of foto (`werk/projectdoc.mjs:794-800`). In het rapport vallen kolommen zonder waarde weg (`werk/projectdoc-rapport.mjs:115-119`); documenten tellen niet als apparaat (`werk/projectdoc-rapport.mjs:85-86`); onderaan "Inloggegevens staan niet in dit rapport" (`werk/projectdoc-rapport.mjs:84`, `werk/projectdoc-rapport.mjs:138`). Het deel Plekken toont per plek ook de notitie en de volgende stap (`werk/projectdoc-rapport.mjs:99-105`). Alle tekst wordt ge-escaped (`werk/projectdoc-rapport.mjs:12`). De PDF wordt niet bewaard (`werk/projectdoc-rapport.mjs:1-3`, `migraties/1143-projectdoc-foto.sql:4`).
- **Gegevens:** leest `projectdoc`, `projectdoc_punt`, `projectdoc_foto`, `projectdoc_modelfoto`, `product_media`, `project`, `klant`.
- **Toets:** `werk/toets-projectdoc.mjs:119`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `installatieVan`, `rapportHtml`, `installatieDeel`, `plekkenDeel`, `tegelsVan` | `werk/projectdoc.mjs:777`, `werk/projectdoc-rapport.mjs:143`, `werk/projectdoc-rapport.mjs:110`, `werk/projectdoc-rapport.mjs:94`, `werk/projectdoc-rapport.mjs:108` |
| de route in de module Project-uitvoering | `oplevering/oplevering.mjs:321` |
