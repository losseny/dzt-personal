# IDT-19 Een account wijzigen of uitzetten

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder wijzigt naam, e-mailadres, rol, de normuren per week of zet het account op inactief.
- **Stand in v1:** aan (`server.mjs:760-787`).
- **Wie:** `beheer.accounts`, met de beperkingen van IDT-22.
- **Schermen:** Command, Accounts, het venster van een account (`accountVenster`, `app.js:2926-2962`).
- **Routes, functie of taak:** `PUT /api/gebruikers/:id` (`server.mjs:760-787`).
- **Regels:** De rol moet in `ROLLEN` staan of `agent` zijn (`server.mjs:762`); `actief` is ja of nee (`server.mjs:763`). De normuren zijn een tekst met hooguit een decimaal, van 0 tot 80, of leeg (`server.mjs:768`). Het eigen account houdt zijn rol, blijft actief en houdt zijn e-mailadres (`server.mjs:770`); het scherm zet die velden bij het eigen account uit (`app.js:2929`, `app.js:2932`, `app.js:2934`). Een ander e-mailadres wist `access_issuer`, `access_subject` en `google_subject` (`server.mjs:776-781`). Een ander e-mailadres of inactief zetten verwijdert alle sessies van het account (`server.mjs:783`). Een inactief account komt bij de volgende aanvraag niet meer binnen (`server.mjs:518`). Audit `gebruiker.gewijzigd` met de gewijzigde velden en bij een ander adres het oude en het nieuwe adres (`server.mjs:784-785`). Een e-mailadres van een ander account geeft 409 (`toets.mjs:406`; de vertaling van de databasefout naar 409 is niet opgezocht). De route vraagt geen `row_version`.
- **Gegevens:** schrijft `gebruiker`, `sessie` (verwijderen), `audit_event`.
- **Toets:** `toets.mjs:373`, `toets.mjs:397-412`, `toets.mjs:573-574`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/gebruikers/:id'` | `server.mjs:760` |
| `accountVenster` | `app.js:2926` |
