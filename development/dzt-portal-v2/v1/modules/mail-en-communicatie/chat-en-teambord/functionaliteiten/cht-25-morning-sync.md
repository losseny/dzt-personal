# CHT-25 Morning sync

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de knop Morning sync klapt elke tegel van het bord uit met de zakelijke agenda, de projecten en de taken met een datum van die collega; bij jezelf ook het aantal eigen to-do's. Alleen lezen.
- **Stand in v1:** achter de flag `teambord` (false), via `bordAan`.
- **Wie:** wie het bord heeft, niet de agent (`teambord/routes.mjs:179`). Een stagiair die kijkt, ziet van een ander minder (zie Regels).
- **Schermen:** de knop Morning sync op `portaal#team` en per tegel een uitgeklapt vak (`portaal/portaal.js:1390-1410`, `portaal/portaal.js:1417-1435`). Dezelfde knop toont ook de open supporttickets zonder eigenaar (`portaal/portaal.js:1422-1429`, module Werk).
- **Routes, functie of taak:** `GET /api/teambordsync` (`teambord/routes.mjs:177-198`); `syncVan` (`teambord/routes.mjs:74-102`).
- **Regels:**
  - Tijdvak: `tot` is vandaag, op maandag de zondag; `week` is maandag plus zes dagen (`teambord/routes.mjs:180`).
  - Wie: de kring (`KRING_SQL`) gefilterd met `opBord` (`teambord/routes.mjs:181-182`).
  - Agenda: alleen als die bij het e-mailadres hoort; de zakelijke afspraken in het tijdvak met tijd, titel en plek (`teambord/routes.mjs:184-185`, `teambord/routes.mjs:87-88`).
  - Projecten: actief, niet afgerond, niet on hold, geen demoklant, waar hij leider of uitvoerder is, met uitvoering deze week of kleur rood; hooguit `SYNC_MAX` (5) (`teambord/routes.mjs:82`, `teambord/routes.mjs:89-91`, `teambord/routes.mjs:187-189`, `teambord/routes.mjs:195-196`).
  - Taken: zijn open projecttaken en tickets met een deadline tot en met `tot`, ook te laat, geen Backlog, op deadline; hooguit vijf getoond, de rest als `meer` (`teambord/routes.mjs:92-97`).
  - To-do's: alleen voor de eigenaar en alleen met `TODO_VLAG` aan, alleen het aantal: open, niet privé, niet gevoelig, niet afgevinkt, Today of met een datum tot en met `tot` (`teambord/routes.mjs:190-194`, `teambord/routes.mjs:97`).
  - Een stagiair die kijkt: geen projecten; van een ander alleen tijden en of de afspraak een plek heeft; geen taken (`teambord/routes.mjs:86-89`, `teambord/routes.mjs:95`). Het getal `meer` blijft dan het aantal taken van die ander (`teambord/routes.mjs:97`; het scherm toont het als "<n> taken", `portaal/portaal.js:1407`).
  - De kop: het aantal projecten met uitvoering vandaag en het aantal taken te laat van wie op het bord staat (`teambord/routes.mjs:100-101`).
  - In het log niets (`teambord/routes.mjs:177`).
- **Gegevens:** leest `gebruiker`, `project`, `klant`, `todo`, `feature_flag`; het open werk via `leesOpenWerk` (`werk/signalen.mjs:16`) en de stand per project via `standenVan` (`werk/projectauto.mjs:236`).
- **Toets:** `teambord/toets.mjs:126` (maandag de hele week, projecten en taken, de stagiair).
- **Zekerheid:** `[gecontroleerd]` voor `teambord/routes.mjs`; `leesOpenWerk`, `standenVan` en `zakelijkeAfspraken` alleen op hun kop gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/teambordsync'`, `syncVan`, `SYNC_MAX` | `teambord/routes.mjs:178`, `teambord/routes.mjs:83`, `teambord/routes.mjs:82` |
| `syncKaart`, de knop | `portaal/portaal.js:1394`, `portaal/portaal.js:1417` |
