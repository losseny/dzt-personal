# LRN-15 Herhaling na 3 en 14 dagen

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** 3 dagen en 14 dagen na het lezen van een stuk krijgt de stagiair een herhaalvraag uit dat stuk. Hij ziet het antwoord en tikt Wist ik of Even terugkijken.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de stagiair schrijft; begeleider en eigenaar lezen de uitkomst als voortgang (`migraties/961-learning.sql:73`, `migraties/961-learning.sql:150-154`).
- **Schermen:** kaart Herhaling op het startscherm (`learning.js:288`, `learning.js:513-519`).
- **Routes, functie of taak:** `herhaalVoor` (`leren/motor.mjs:128-142`), aangeroepen in `zelf` (`learning/routes.mjs:217`); `POST /api/learning` met `herhaal` (`learning/routes.mjs:462-469`).
- **Regels:** ronde 3 vraagt de eerste herhaalvraag, ronde 14 de laatste; de oudste openstaande eerst; één per keer (`leren/motor.mjs:128-142`). Alleen ronde 3 of 14 en uitkomst `wist` of `terug`; het stuk moet gelezen zijn (`learning/routes.mjs:464-465`). Drie keer `terug` in twee weken komt bij "waar het vastloopt" (`learning/routes.mjs:149`, `learning/routes.mjs:162-163`). Tijdens meekijken wordt de herhaling niet gelezen (`learning/routes.mjs:198`).
- **Gegevens:** schrijft `learning.herhaal`; leest `learning.stuk.herhaal`.
- **Toets:** geen apart blok gevonden; de herhaling valt onder `learning/toets.mjs:371` `[onbekend]` of hij daar wordt beweerd.
- **Zekerheid:** `[gecontroleerd]` voor de code.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herhaalVoor` | `leren/motor.mjs:128` |
| `case 'herhaal'` | `learning/routes.mjs:462` |
| `herhaalKaart` | `learning.js:513` |
