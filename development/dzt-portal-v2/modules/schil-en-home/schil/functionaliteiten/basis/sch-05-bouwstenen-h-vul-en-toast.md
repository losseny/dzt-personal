# SCH-05 De bouwstenen van elke schil: `h`, `vul` en `toast`

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** drie functies waarmee elk scherm elementen maakt, een houder vult en een melding onderin toont.
- **Stand in v1:** aan; geen flag (`dzt-schil.js:54-100`). `[gecontroleerd]`.
- **Wie:** geen recht; hulpfuncties.
- **Schermen:** geen eigen scherm; de melding verschijnt in het element met id `toast` van de pagina (`dzt-schil.js:83`).
- **Routes, functie of taak:** geen route. `window.h` (`dzt-schil.js:54-67`), `window.vul` (`dzt-schil.js:78`), `window.toast` en `toast.weg` (`dzt-schil.js:82-100`).
- **Regels:** `h`: een attribuut dat met `on` begint wordt een luisteraar, `class` wordt `className`, `html` wordt `innerHTML`, een bestaande eigenschap wordt gezet en de rest wordt een attribuut (`dzt-schil.js:59-63`); `null` en `false` als kind vallen weg (`dzt-schil.js:65`). Het commentaar zegt dat `html` alleen voor vaste iconen uit de eigen code is (`dzt-schil.js:53`); de functie zelf controleert dat niet. `toast`: zonder element `#toast` gebeurt er niets (`dzt-schil.js:84`); de melding wordt als popover opnieuw getoond zodat hij boven een open venster ligt (`dzt-schil.js:85-89`); met een knop blijft hij 10000 ms staan, zonder knop 55 ms per teken met een minimum van 3200 en een maximum van 7000 ms, of de meegegeven duur (`dzt-schil.js:98`).
- **Gegevens:** geen.
- **Toets:** `sales/toets.mjs:17` en `sales/toets.mjs:140` (het gedeelde blok).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.h` | `dzt-schil.js:54` |
| `window.vul` | `dzt-schil.js:78` |
| `window.toast` | `dzt-schil.js:82` |
