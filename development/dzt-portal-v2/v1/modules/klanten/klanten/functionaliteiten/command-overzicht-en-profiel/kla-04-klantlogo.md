# KLA-04 Klantlogo

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het icoon van de eigen website van de klant, door de server opgehaald; zonder logo toont het scherm de beginletters.
- **Stand in v1:** aan, zonder flag (`klanten/routes.mjs:375`, `klanten/routes.mjs:218-232`). `[gecontroleerd]`.
- **Wie:** elk account op deze route; de variant voor het team staat in KLA-30.
- **Schermen:** Command, lijst en kop van het profiel (`klLogo`, `app.js:8840-8849`, `app.js:8864`, `app.js:9121`).
- **Routes, functie of taak:** `GET /api/klanten/:id/logo` (`klanten/routes.mjs:375`), `logoRoute` (`klanten/routes.mjs:218`), `haalLogo` (`klanten/logo.mjs:95-104`).
- **Regels:** alleen voor een klant met een gekoppeld profiel, anders 404 zonder iets te onthouden (`klanten/routes.mjs:222-223`); de host komt uit het veld Website, anders het eerste domein dat niet algemeen en niet het eigen domein is (`klanten/routes.mjs:165-168`); een gevonden logo blijft een week in het geheugen, een mislukte poging een dag (`klanten/routes.mjs:220`); het antwoord mag een dag in de browser blijven (`klanten/routes.mjs:231`). Ophalen: alleen https op poort 443 met een hostnaam, geen IP en geen gebruikersnaam (`klanten/logo.mjs:37-38`, `klanten/logo.mjs:45`); interne en gereserveerde adressen worden bij elke verbinding geweigerd, ook na een redirect (`klanten/logo.mjs:16-35`); hooguit 3 redirects, 4000 ms en 300000 bytes per verzoek (`klanten/logo.mjs:12`, `klanten/logo.mjs:49-61`, `klanten/logo.mjs:65`); hooguit 5 kandidaten, apple-touch-icon eerst, nooit SVG (`klanten/logo.mjs:82-91`, `klanten/logo.mjs:100`); het type uit de eerste bytes: png, ico, jpeg, gif of webp (`klanten/logo.mjs:71-79`). Nooit een logodienst van derden (`klanten/logo.mjs:2-3`).
- **Gegevens:** leest `externe_ref` en de klantgegevens van KLA-10; schrijft niets in de database.
- **Toets:** `klanten/toets.mjs:10` en verder (interne adressen, iconen, type).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `logoRoute`, `hostVan` | `klanten/routes.mjs:218`, `klanten/routes.mjs:165` |
| `haalLogo`, `intern`, `soort`, `iconen` | `klanten/logo.mjs:95`, `klanten/logo.mjs:16`, `klanten/logo.mjs:71`, `klanten/logo.mjs:82` |
