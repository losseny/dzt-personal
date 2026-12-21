# GEH-09 Een bron van Notion helemaal lezen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een functie leest alle pagina's van één bron en geeft per pagina een id en een titel terug, of wat de aanroeper per pagina laat maken. Andere modules gebruiken haar ook.
- **Stand in v1:** aan. Met een `db` en de vlag `crm.postgres` aan komen de bronnen die `isCrmBron` herkent uit PostgreSQL (`koppeling.mjs:44`); de vlag begint op `false` (`migraties/1216-crm.sql:21`).
- **Wie:** geen recht in de functie; de aanroeper keurt.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `leesNotionBron(bron, opties)` (`koppeling.mjs:43-67`) en `naarRijen` (`koppeling.mjs:25-35`).
- **Regels:** Bij Notion: `POST` naar `/v1/data_sources/<bron>/query` met 100 per pagina, een eventueel filter en de cursor (`koppeling.mjs:48-51`), met de kop `notion-version` `2025-09-03` (`koppeling.mjs:17`, `koppeling.mjs:50`) en een timeout van 30.000 ms (`koppeling.mjs:49`). Bij 429 wacht de functie de tijd uit `retry-after` of 2 seconden, hooguit 30 seconden (`koppeling.mjs:55`); na meer dan tien keer 429 volgt een fout 502 (`koppeling.mjs:54`). Een ander antwoord dat niet goed is geeft 502, met een toevoeging bij 401 of 404 (`koppeling.mjs:57`). Geen JSON: 502 (`koppeling.mjs:59`). `has_more` onwaar: klaar (`koppeling.mjs:61`). Geen `has_more` of geen cursor: 502 (`koppeling.mjs:62`). Tussen twee pagina's wacht de functie `tempoMs`, standaard 350 ms (`koppeling.mjs:43`, `koppeling.mjs:64`). Na 50 pagina's stopt zij met de fout `meer dan 5000 rijen` (`koppeling.mjs:47`, `koppeling.mjs:66`). Zonder `vorm` telt een pagina alleen mee met een id van 32 hexadecimale tekens, een titel, niet in de prullenbak en niet gearchiveerd; de titel wordt op 300 tekens afgekapt (`koppeling.mjs:29-32`). Met `vorm` bepaalt de aanroeper de rij en valt `null` weg (`koppeling.mjs:28`).
- **Gegevens:** geen eigen tabel; met de vlag aan leest `leesCrm` (`klanten/crm-db.mjs`, niet gelezen).
- **Toets:** de zelftoets `node koppeling.mjs --toets` voor 429 en geen JSON (`koppeling.mjs:180-184`), in de keten (`package.json:18`); `klanten/toets-crm.mjs:11` importeert de functie (niet gelezen).
- **Zekerheid:** `[gecontroleerd]` voor de tak naar Notion; de tak naar PostgreSQL is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesNotionBron`, `naarRijen` | `koppeling.mjs:43`, `koppeling.mjs:25` |
| `NOTION_BRONNEN` (de id's van drie bronnen, niet overgenomen) | `koppeling.mjs:18-22` |
| `NOTION`, `NOTION_VERSIE` | `koppeling.mjs:16-17` |
