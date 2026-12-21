# KPO-24 Logins voor de klant en het wachtwoord na de code

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de logins die DZT voor de klant markeerde, met naam, gebruikersnaam en link. Het wachtwoord komt pas na de huidige code uit de authenticator-app, staat een minuut in beeld en kan gekopieerd worden.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** het wachtwoord alleen rol `klant`; de voorvertoning ziet de rijen en "Customer only" (`klantportaal/routes.mjs:498`, `klantportaal/scherm.js:702`).
- **Schermen:** `/mijn#docs`, blok Logins (`klantportaal/scherm.js:699-724`).
- **Routes, functie of taak:** `GET /api/mijn`, deel logins (`klantportaal/routes.mjs:352-354`); `POST /api/mijnwachtwoord` (`klantportaal/routes.mjs:496-514`); `metCode` uit de klantlogin (`klantportaal/login.mjs:208-219`).
- **Regels:** alleen `projectdoc`-rijen met `voor_klant` en een login of wachtwoord; in de lijst of er een wachtwoord is, nooit het wachtwoord (`klantportaal/routes.mjs:353-354`). De code is 6 cijfers (`klantportaal/routes.mjs:501`). Alleen een rij van een lopend project van deze klant (`klantportaal/routes.mjs:502-504`). Zonder klantlogin of kluis 503 (`klantportaal/routes.mjs:505`). Een foute code telt mee voor het slot van de login (`klantportaal/login.mjs:194-206`). Hooguit 20 per account per dag, geteld in de audit onder een advisory lock (`klantportaal/routes.mjs:32`, `klantportaal/routes.mjs:507-510`). Audit `klantportaal.wachtwoord` met de regel, nooit de waarde (`klantportaal/routes.mjs:511`). Het wachtwoord wordt met de kluis geopend, gebonden aan `projectdoc:<project>` (`klantportaal/routes.mjs:512`). Nooit in een bon: `/api/mijnwachtwoord` staat in `ZONDER_BON` (`server.mjs:1116`). Het scherm haalt het na 60 seconden weg (`klantportaal/scherm.js:713`). Wie `voor_klant` zet: de module Projectdocumenten (`werk/projectdoc.mjs:375-379`). Niet geweigerd bij alleen offertes (`klantportaal/routes.mjs:496-514`).
- **Gegevens:** leest `projectdoc`, `klant_login`; schrijft `klant_login` (teller), `audit_event`.
- **Toets:** `klantportaal/toets-login.mjs:219`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/mijnwachtwoord'`, `MAX_WACHTWOORD_PER_DAG` | `klantportaal/routes.mjs:496`, `klantportaal/routes.mjs:32` |
| `metCode`, `huidigeCode` | `klantportaal/login.mjs:208`, `klantportaal/login.mjs:194` |
| `loginsBlok` | `klantportaal/scherm.js:699` |
