# MKT-19 De schil van Marketing en de ingangen elders

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigen pagina van Marketing met tabbladen en menu; daarnaast de plekken in andere schermen die naar Marketing leiden.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** iedereen die in Marketing mag; Video's en Beheer alleen de eigenaar.
- **Schermen:** `marketing/marketing.html` (pad `/marketing`, `server.mjs:1235`) met `/dzt-schil.js` en `/dzt-app.css` (`marketing/marketing.html:6-7`). Op een telefoon een tabbalk met Bord, Agenda en Resultaten plus Menu; het menu en de zijbalk tonen alle blokken (`marketing/scherm.js:270-278`). De weergave volgt de hash: `#bord`, `#agenda`, `#resultaten`, `#video`, `#beheer`, `#nieuw`, `#post/<id>` (`marketing/scherm.js:285-298`). Elders: het menu van de schil onder Bedrijf (`dzt-schil.js:674`); de lijst van modules in Command (`app.js:542`); een knop LinkedIn-posts beoordelen in het scherm Achtergrond van Command (`app.js:3296`, functie `achtergrondTab`, `app.js:3193`); een tegel met het aantal posts in review op het sectiedashboard Bedrijf (`sectie/sectie.mjs:136`, `sectie/sectie.mjs:146`, `sectie/sectie.mjs:153`); een melding in de inbox (MKT-09).
- **Routes, functie of taak:** `GET /api/ik` met `marketing: true` (`server.mjs:668`); de tegel leest `GET /api/marketing` (`sectie/sectie.mjs:136`).
- **Regels:** een post die niet in de geladen lijst staat, wordt eerst opnieuw opgehaald; bestaat hij niet, dan een melding met een link naar het bord (`marketing/scherm.js:289-293`). De tegel telt de posts waarvan de status met `review_` begint (`sectie/sectie.mjs:146`).
- **Gegevens:** geen eigen tabel.
- **Toets:** `marketing/toets.mjs:56` (de paden op het portaal); de schermen zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; welk account het sectiedashboard Bedrijf ziet, is niet nagelopen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `BLOKKEN`, `schil`, `toon` | `marketing/scherm.js:270`, `marketing/scherm.js:271`, `marketing/scherm.js:281` |
| Menu-item, Command-lijst, knop in Achtergrond, sectietegel | `dzt-schil.js:674`, `app.js:542`, `app.js:3296`, `sectie/sectie.mjs:153` |
