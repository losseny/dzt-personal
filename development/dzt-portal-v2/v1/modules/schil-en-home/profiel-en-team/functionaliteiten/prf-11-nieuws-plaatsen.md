# PRF-11 Nieuws plaatsen

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar en wie het recht heeft plaatsen een nieuwsbericht met een titel, een tekst, een link en de rollen voor wie het is.
- **Stand in v1:** de route is aan, zonder flag (`team/jedag.mjs:206-221`). Het formulier staat alleen op `#jedag` in Command (`app.js:1369-1374`), dat op het portaal is doorgestuurd (PRF-14); in `portaal/portaal.js` is geen formulier gevonden. `[gecontroleerd]`.
- **Wie:** de eigenaar of het recht `nieuws.schrijven`; anders 404 (`team/jedag.mjs:207`). Het recht is in de migratie aan de rol `techlead` gegeven (`migraties/1015-nieuws-doel.sql:54`).
- **Schermen:** Command, `#jedag`: Bericht plaatsen (`app.js:1369-1374`). Het formulier heeft geen veld voor rollen en stuurt titel, tekst en link (`app.js:1373`).
- **Routes, functie of taak:** `POST /api/jedag` met `{ nieuws: { titel, tekst, rollen, link } }` (`team/jedag.mjs:206-221`).
- **Regels:** Een onbekend veld geeft 400 (`team/jedag.mjs:209`). Titel 1 tot 200 tekens, tekst hooguit 2000 (`team/jedag.mjs:210-211`). Rollen alleen uit `ROLLEN_NIEUWS` (`team/jedag.mjs:89`, `team/jedag.mjs:212`); leeg betekent iedereen (`team/jedag.mjs:95`). Een link begint met `https://`, `/learning#` of `#` (`team/jedag.mjs:213`). Per schrijver een slot in de transactie; dezelfde schrijver met dezelfde titel binnen twee minuten plaatst geen tweede bericht (`team/jedag.mjs:214-216`). Audit `nieuws.geplaatst` (`team/jedag.mjs:219`). Het systeem schrijft zelf ook nieuws met een lege `door` (commentaar `migraties/1015-nieuws-doel.sql:3-4`); dat gebeurt niet in deze module.
- **Gegevens:** schrijft `learning.nieuws`, `audit_event`.
- **Toets:** `learning/toets.mjs:1145-1162`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de tak `nieuws` | `team/jedag.mjs:206` |
| `ROLLEN_NIEUWS` | `team/jedag.mjs:89` |
| het formulier | `app.js:1369` |
