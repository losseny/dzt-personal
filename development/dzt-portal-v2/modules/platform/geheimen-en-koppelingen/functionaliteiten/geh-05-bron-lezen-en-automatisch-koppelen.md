# GEH-05 De bron lezen en automatisch koppelen op unieke naam

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder laat de lijst van klanten en projecten uit de bron lezen (Notion of, met de vlag aan, PostgreSQL). Het systeem bewaart de titels en koppelt elke klant en elk project waarvan de naam aan beide kanten precies één keer voorkomt.
- **Stand in v1:** aan. De bron hangt af van de vlag `crm.postgres` (beginwaarde `false`, `migraties/1216-crm.sql:21`): aan leest uit PostgreSQL, uit leest bij Notion (`koppeling.mjs:44`, `koppeling.mjs:95-96`).
- **Wie:** `koppeling.beheer` (`koppeling.mjs:88`, `koppeling.mjs:93`).
- **Schermen:** Command, Instellingen › Koppelingen, de knop Notion lezen en koppelen (`app.js:3034-3039`).
- **Routes, functie of taak:** `POST /api/koppelen` (`koppeling.mjs:92-124`), aangesloten in `server.mjs:975`.
- **Regels:** Zonder het recht: 403 (`koppeling.mjs:88`). Met de vlag aan is geen sleutel nodig; anders komt de sleutel uit de server-opties of uit het geheim `notion-lezen` (`koppeling.mjs:95-96`). Geen van beide: 409 met een uitleg hoe de sleutel te maken (`koppeling.mjs:97-98`). Gelezen worden de typen `klant` en `project`; `deal` is uitgefilterd (`koppeling.mjs:100`). Beide bronnen worden helemaal gelezen voor er iets wordt geschreven (`koppeling.mjs:100`); een leesfout gooit (`koppeling.mjs:41`). Per type worden de rijen van `externe_bron` voor die bron en dat type gewist en opnieuw gevuld (`koppeling.mjs:104-107`). In aanmerking komen alleen klanten of projecten zonder rij in `externe_ref` en externe rijen die nog niet gekoppeld zijn (`koppeling.mjs:111-115`). `exacteParen` bepaalt de paren (zie [GEH-10](geh-10-namen-normaliseren-en-unieke-paren.md)). Elk paar komt in `externe_ref` met methode `exacte_naam` en wie het deed (`koppeling.mjs:116-119`). Bestaande koppelingen blijven staan (`koppeling.mjs:111-114`, `toets.mjs:1508-1509`). Audit `koppeling.notion_gelezen` met de tellingen (`koppeling.mjs:122`). Het antwoord is `{ gelezen, gekoppeld }` per type (`koppeling.mjs:123`). De controle `if (type === 'deal') continue` wordt door het filter ervoor niet bereikt (`koppeling.mjs:109`, `koppeling.mjs:100`). De keuze van interne rijen kijkt niet naar `actief` (`koppeling.mjs:111`).
- **Gegevens:** leest `klant`, `project`, `externe_ref`; schrijft `externe_bron`, `externe_ref`, `audit_event`; leest `feature_flag` via `crmAan` (`klanten/crm-db.mjs`, niet gelezen).
- **Toets:** `toets.mjs:1493-1496`, `toets.mjs:1508-1509`.
- **Zekerheid:** `[gecontroleerd]` voor de route. Wat `crmAan` en `leesCrm` doen (`klanten/crm-db.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/koppelen'`, `beheer` | `koppeling.mjs:92`, `koppeling.mjs:88` |
| de knop op het scherm | `app.js:3034` |
| aansluiting in de server | `server.mjs:975` |
