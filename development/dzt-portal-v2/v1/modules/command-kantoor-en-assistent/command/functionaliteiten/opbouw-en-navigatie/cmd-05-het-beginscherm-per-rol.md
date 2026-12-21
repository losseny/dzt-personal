# CMD-05 Het beginscherm per rol

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder hash opent Command op het startscherm Open (`#vandaag`) voor wie `cc.eigenaar` heeft en op Je dag (`#jedag`) voor
  iedereen anders.
- **Stand in v1:** aan. Op het portaal gaan beide naar Home `/` ([CMD-12](../portaal/cmd-12-schermen-doorsturen-naar-het-portaal.md)).
- **Wie:** `cc.eigenaar` tegenover de rest (`app.js:383`).
- **Schermen:** `#vandaag` (`toonHome`, [CMD-30](../startscherm/cmd-30-het-startscherm-open-van-de-eigenaar.md)); `#jedag` (`toonJeDag`,
  `app.js:1305`, module profiel-en-team).
- **Routes, functie of taak:** `toon` (`app.js:383-384`); het actieve menu-item (`app.js:266`).
- **Regels:**
  - Het beginscherm kijkt alleen naar `cc.eigenaar` (`app.js:383`); het menu-item Open kijkt naar `isEigenaar()`, dat ook het
    e-mailadres vergelijkt (`app.js:240`, `app.js:3124`). Zie [knelpunten](../../knelpunten.md).
  - Het commentaar op `app.js:265` zegt dat de eigenaar op Je dag begint; de code op `app.js:266` en `app.js:383` laat hem op Open
    beginnen (19 november 2026, K2, `app.js:381`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `thuis` | `app.js:383` |
| Actief item | `app.js:265-268` |
