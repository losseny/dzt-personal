# HOM-68 De knop Volgende in de kop van het portaal

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een knop in de kop met een teller. Elke tik gaat naar de volgende stapel en daarna weer naar de eerste.
- **Stand in v1:** aan (`dzt-schil.js:1019-1047`). In de persoonlijke Home is de knop in de kop verborgen en staat hij in het eigen menu (`portaal/portaal.html:288`, `portaal/portaal.js:902`). `[gecontroleerd]`.
- **Wie:** Wie het veld `command` uit `GET /api/ik` heeft; voor een ander wordt de knop verwijderd (`dzt-schil.js:1024`, `dzt-schil.js:1040`).
- **Schermen:** De kop van elke schil die `dzt-schil.js` laadt.
- **Routes, functie of taak:** Leest `GET /api/volgende` (`dzt-schil.js:1025`). Functies: `leesVolgende`, `gaVolgende`, `volgendeKnop`.
- **Regels:** De teller wordt gelezen bij het laden, elke 120000 ms en als het tabblad weer zichtbaar wordt; niet bij een verborgen tabblad (`dzt-schil.js:1024`, `dzt-schil.js:1028`). De laatst bezochte stapel staat in `sessionStorage` onder `dzt-volgende`; de volgende tik neemt de stapel erna (`dzt-schil.js:1031-1034`). Is die stapel de huidige pagina en zijn er meer, dan slaat de knop hem over (`dzt-schil.js:1033`). Zonder stapels doet een tik niets en is de knop grijs (`dzt-schil.js:1030`, `dzt-schil.js:1047`). Een teller boven 99 toont `99+` (`dzt-schil.js:1044`). Lukt het lezen niet, dan blijft de knop staan met de oude stand of zonder getal (`dzt-schil.js:1025`).
- **Gegevens:** Op het toestel: `dzt-volgende` in `sessionStorage`.
- **Toets:** geen toets gevonden voor de knop.
- **Zekerheid:** `[gecontroleerd]`; `dzt-schil.js` hoort bij de module Schil en is alleen op de regels 1019-1047 gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesVolgende`, `gaVolgende`, `volgendeKnop` | `dzt-schil.js:1023`, `dzt-schil.js:1029`, `dzt-schil.js:1037` |
