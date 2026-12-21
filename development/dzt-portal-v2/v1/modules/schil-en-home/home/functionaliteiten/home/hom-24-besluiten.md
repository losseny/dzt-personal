# HOM-24 Besluiten: wat alleen de eigenaar kan beslissen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een paneel met projecten waarvoor een projectleider aangewezen moet worden en de open to-do's waarvan de naam een besluit noemt.
- **Stand in v1:** aan (`portaal/portaal.js:431-437`). `[gecontroleerd]`.
- **Wie:** De eigenaar: `cc.eigenaar` plus `ik.command` (`portaal/portaal.js:252`, `portaal/portaal.js:385`).
- **Schermen:** Home, alle skins; in de persoonlijke Home als tab Besluiten met ook de rijen na de eerste vier (`portaal/portaal.js:571-574`).
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/werkprojecten` en `GET /api/todo` (`portaal/portaal.js:266`, `portaal/portaal.js:269`).
- **Regels:** Een project telt als het niet is afgerond en een blokkade van de soort `geen_leider` heeft; hooguit drie (`portaal/portaal.js:284`, `portaal/portaal.js:435`). Een to-do telt als het woord besluit in de naam staat en de status niet `Done` of `Archived` is; hooguit vier, hoge prioriteit eerst (`portaal/portaal.js:433-436`). Wie niet de rustige Home heeft, ziet de regels voor de projectleider in Vandaag te doen (`portaal/portaal.js:401`).
- **Gegevens:** Leest via de routes van Werk en de to-do's; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `besluitTodos`, `besluiten`, `besluitPan` | `portaal/portaal.js:433-437` |
| `zonderPm` | `portaal/portaal.js:284` |
