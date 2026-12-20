# SCH-30 De knop Volgende: langs wat op je wacht

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop met een getal stuurt de gebruiker bij elke tik naar de volgende stapel die op hem wacht en daarna weer naar de eerste.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** alleen wie `command` heeft in `/api/ik` (`dzt-schil.js:1024`, `dzt-schil.js:1040`); de route beslist ook.
- **Schermen:** `header.kop` en `.appbar` (of daarin `.ov-rechts`) van elke schil op het portaal (`dzt-schil.js:1285-1288`); op een scherm van ten hoogste 1080 px breed is de knop in `.appbar` verborgen (`dzt-schil.js:1021`).
- **Routes, functie of taak:** `GET /api/volgende` (`dzt-schil.js:1025`; module home, map `volgende/`). `leesVolgende` (`dzt-schil.js:1023-1027`), `gaVolgende` (`dzt-schil.js:1029-1036`), `volgendeKnop` (`dzt-schil.js:1037-1048`).
- **Regels:** de stand wordt gelezen bij het laden, elke 120000 ms en bij terug in beeld, alleen als het venster zichtbaar is (`dzt-schil.js:1024`, `dzt-schil.js:1028`). De laatst bezochte stapel staat in `sessionStorage` onder `dzt-volgende`; de volgende tik neemt de stapel erna en slaat de stapel over waar de gebruiker al is (`dzt-schil.js:1031-1035`). Zonder iets dat wacht is de knop grijs zonder getal (`dzt-schil.js:1044-1047`). Boven 99 staat er `99+` (`dzt-schil.js:1044`).
- **Gegevens:** geen tabel; `sessionStorage` `dzt-volgende`.
- **Toets:** `volgende/toets.mjs` (niet gelezen op dit onderdeel; het bestand leest `dzt-schil.js` voor de kleurregel, `volgende/toets.mjs:11`).
- **Zekerheid:** `[gecontroleerd]` voor de knop; de route is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesVolgende`, `gaVolgende`, `volgendeKnop` | `dzt-schil.js:1023`, `dzt-schil.js:1029`, `dzt-schil.js:1037` |
