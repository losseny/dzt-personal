# OFF-18 Status wisselen en een nieuwe versie

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de status van een offerte wisselen: concept naar verstuurd (de versie wordt vastgezet), verstuurd naar akkoord, afgewezen of
  vervallen, een nieuwe versie maken van een verstuurde, afgewezen of vervallen offerte, of een verstuurde import terug naar concept zetten.
  Akkoord staat apart in OFF-19.
- **Stand in v1:** aan (`sales.mjs:240-346`, `sales.mjs:1161-1179`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:1177`); akkoord alleen de eigenaar (`sales.mjs:243`).
- **Schermen:** knoppen in het detail: Markeer verstuurd, Akkoord, Afgewezen, Vervallen, Nieuwe versie, Terug naar concept
  (`sales/schermen.js:905-921`); in de lijst het keuzemenu onder het statuslabel met concept, verstuurd, akkoord en afgewezen
  (`sales/schermen.js:256-281`). Beide via `offerteStatus.wissel` met een vraag per overgang (`offertestatus.js:7-14`, `offertestatus.js:32-51`).
- **Routes, functie of taak:** `POST /api/offertes/:id/status` (`sales.mjs:1161`); `statusWissel` (`sales.mjs:240`).
- **Regels:**
  - verstuurd: alleen vanaf concept, de PDF moet bij de inhoud horen en de kitcontrole groen zijn (een import heeft geen kitcontrole)
    (`sales.mjs:257-260`); er komt een `offerte_versie` met snapshot, PDF, beide sha256, kitversie (of `import`), totalen en de HTML
    (`sales.mjs:261-266`); de snapshot neemt vaste velden in gesorteerde volgorde (`sales.mjs:181-187`);
  - akkoord, afgewezen, vervallen: alleen vanaf verstuurd; de vaste versie krijgt de status met bewijs, wie en wanneer (`sales.mjs:267-272`);
  - nieuwe versie: vanaf verstuurd, afgewezen of vervallen, niet bij een import; een open uitgegeven versie vervalt met de reden "vervangen door
    nieuwe versie"; de offerte krijgt versie plus één en verliest PDF en controle (`sales.mjs:278-284`);
  - terug naar concept bij een import: alleen vanaf verstuurd; de vaste versie gaat weg via `offerte_import_terug`, versie en PDF blijven
    (`sales.mjs:273-277`, `migraties/1012-offerte-import-terug.sql:7-18`);
  - een andere status geeft 400 (`sales.mjs:285`); elke wissel hoogt `row_version` op (`sales.mjs:286`);
  - de database laat een vaste versie alleen één keer van `uitgegeven` naar een besluit gaan en de inhoud nooit wijzigen
    (`migraties/1013-termijnen-en-verwijderen.sql:25-39`);
  - audit `offerte.<status>`, `offerte.nieuwe_versie` of `offerte.terug_naar_concept` (`sales.mjs:344`);
  - het scherm vraagt bij verstuurd of de PDF zelf gemaild is, want het portaal verstuurt niets (`offertestatus.js:10`).
- **Gegevens:** schrijft `offerte`, `offerte_versie`.
- **Toets:** `toets.mjs:1403-1442` (FUND-07), `offertestatus-toets.mjs`, `toets-offerteimport.mjs:177`, `toets-offerteimport.mjs:208`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/status'`, `statusWissel`, `snapshot` | `sales.mjs:1161`, `sales.mjs:240`, `sales.mjs:181` |
| `offerteStatus.wissel`, `VRAGEN` | `offertestatus.js:32`, `offertestatus.js:7` |
| `statusMenu`, `offerteStatusZet` | `sales/schermen.js:256`, `sales/schermen.js:84` |
| Trigger `offerteversie_slot` | `migraties/1013-termijnen-en-verwijderen.sql:25` |
