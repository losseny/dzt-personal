# KPO-41 Sign-in settings en de aangemelde inlogpagina

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Sign-in settings toont per onderdeel één regel en één knop: two-step sign-in, passkeys en het aantal herstelcodes. Wie al aangemeld is en de inlogpagina opent, ziet zijn adres, de apps waar hij met de DZT-login in mag, voor het team de klantportalen waar hij mag meekijken, Sign-in settings en Sign out.
- **Stand in v1:** achter de flag `klantportaal`.
- **Wie:** het aangemelde account, ook een teamaccount met een login voor een app (`klantportaal/login.mjs:178`, `klantportaal/login.mjs:658-664`).
- **Schermen:** venster Sign-in settings (`klantportaal/login.js:116-186`); blok `#aangemeld` (`klantportaal/login.html:113-119`, `klantportaal/login.js:205-213`).
- **Routes, functie of taak:** `POST /auth/klant/beveiliging` (`server.mjs:1359`); `beveiliging` (`klantportaal/login.mjs:556-571`).
- **Regels:** alleen met een sessie, anders 401 (`klantportaal/login.mjs:178`, `klantportaal/login.mjs:557`). De apps komen uit `login_app` met toegang, met het adres van het vaste terugadres (`klantportaal/login.mjs:561-562`). De portalen: de democlant en klanten waar het account leider is van een lopend project, niet voor de rollen klant, partner, stagiair, kantoorscherm of marketing, hooguit 20, met een adres op `app.dztechnologies.dev/mijn?klant=` (`klantportaal/login.mjs:564-566`). Een code of wachtwoord vraagt het venster pas als een handeling het nodig heeft (`klantportaal/login.js:135-144`).
- **Gegevens:** leest `klant_passkey`, `klant_herstelcode`, `login_app`, `login_app_toegang`, `klant`, `project`, `klant_login`, `gebruiker`.
- **Toets:** `klantportaal/toets-login.mjs:150`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `beveiliging` (server) | `klantportaal/login.mjs:556` |
| `beveiliging` (venster), `toonAangemeld` | `klantportaal/login.js:116`, `klantportaal/login.js:205` |
