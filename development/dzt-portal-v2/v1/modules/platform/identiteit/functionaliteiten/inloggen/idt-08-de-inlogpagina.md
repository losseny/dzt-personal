# IDT-08 De inlogpagina

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie zonder aanmelding een pagina opent, krijgt een pagina met de knop Inloggen met Google en zo nodig een vaste foutmelding.
- **Stand in v1:** aan op `app.` en `uren.` en lokaal; op de adressen met alleen Access komt een JSON-antwoord 401 of 503 (`server.mjs:1494-1496`).
- **Wie:** iedereen zonder aanmelding.
- **Schermen:** `login.html`, geserveerd op elk pad dat geen `/api/` is.
- **Routes, functie of taak:** geen eigen route: het antwoord op een `GET` zonder identiteit (`server.mjs:1494-1495`).
- **Regels:** De pagina komt met status 401, zodat een servicewerker hem niet als schil bewaart (`server.mjs:1493-1495`). De plek `{{melding}}` in `login.html:34` wordt gevuld met een van de vaste teksten uit `LOGIN_MELDING` op de sleutel uit `?login=` (`geen-account`, `niet-ingericht`, `mislukt`, `te-vaak`); een andere waarde geeft geen melding (`server.mjs:1251-1259`, `server.mjs:1495`). Er komt geen tekst uit de adresbalk op de pagina (`server.mjs:1250`). Als de aanmelding niet te controleren is (`onbereikbaar`), komt de pagina niet maar 503 (`server.mjs:1494`, `server.mjs:1496`). De pagina laadt `/dzt-schil.js` en `/dzt-app.css` (`login.html:8-9`); die twee, het logo en de lettertypen zijn zonder aanmelding te halen (`server.mjs:1320-1326`). De knop is een link naar `/auth/google` (`login.html:35`).
- **Gegevens:** geen.
- **Toets:** `toets.mjs:2771-2890` (het blok Inloggen met Google; welke bewering over de pagina gaat is niet nagelopen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `login.html` | `login.html:30-36` |
| `LOGIN_MELDING` | `server.mjs:1251` |
| Het antwoord zonder identiteit | `server.mjs:1487-1497` |
