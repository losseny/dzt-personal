# KPO-34 Aanmelden met e-mail, wachtwoord en code

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant meldt zich aan op `mijn.dztechnologies.dev`. Het scherm vraagt eerst e-mail en wachtwoord; is MFA aan, dan daarna de code uit de app of een herstelcode. Alle fouten geven dezelfde melding.
- **Stand in v1:** achter de flag `klantportaal`: uit geeft elke `/auth/klant/`-route behalve `uit` 404 (`server.mjs:1366-1367`).
- **Wie:** iedereen op de host `mijn.`; slagen kan een actief account met rol `klant` en toegang, of iemand met toegang tot een app, nooit de agent (`klantportaal/login.mjs:103-107`, `klantportaal/login.mjs:481`).
- **Schermen:** de inlogpagina `klantportaal/login.html` op `/` zonder sessie, `/aanmelden` en `/welkom` (`server.mjs:1352`, `server.mjs:1354`, `server.mjs:1492`); formulier `#inloggen` (`klantportaal/login.html:49-62`, `klantportaal/login.js:236-259`).
- **Routes, functie of taak:** `POST /auth/klant/in` (`server.mjs:1358`, `server.mjs:1371`); `inloggen` (`klantportaal/login.mjs:464-526`).
- **Regels:** alleen POST met JSON en CSRF-controle (`server.mjs:1364-1365`). Per IP hooguit 20 pogingen per tien minuten, gedeeld met andere inlogroutes (`server.mjs:1266-1273`, `server.mjs:1369`). Wachtwoord met scrypt, `N = 2^15` (`klantportaal/login.mjs:67-77`); een onbekend adres rekent met een vaste nephash even lang (`klantportaal/login.mjs:141`, `klantportaal/login.mjs:482`). Na 10 foute wachtwoorden in een uur op hetzelfde adres eerst een minuut wachten (429), behalve op een toestel dat dit account kent (`klantportaal/login.mjs:466-474`, `klantportaal/inlogfout.mjs:24-28`). Vijf foute codes bij een goed wachtwoord zet het account 15 minuten op slot; een fout wachtwoord telt daar niet voor (`klantportaal/login.mjs:509-516`). Een code geldt in het huidige tijdvak of één ervoor of erna; een code werkt maar één keer (`klantportaal/login.mjs:57-64`). Goed wachtwoord met MFA en nog geen code: antwoord `{ stap: 'mfa' }` zonder poging (`klantportaal/login.mjs:498-500`, `klantportaal/login.mjs:521`). De melding bij een fout is één vaste tekst (`klantportaal/login.mjs:91`, `klantportaal/login.mjs:518`). Audit `sessie.ingelogd` en bij een slot `klantlogin.op_slot` (`klantportaal/login.mjs:508`, `klantportaal/login.mjs:515`). Elk wachtwoordveld heeft een knop Show (`klantportaal/login.js:197-202`).
- **Gegevens:** leest `gebruiker`, `klant_login`, `klant_toegang`, `login_app_toegang`, `login_app`, `klant_toestel`; schrijft `klant_login`, `sessie`, `inlog_fout`, `klant_herstelcode`, `audit_event`.
- **Toets:** `klantportaal/toets-login.mjs:113`, `:125`, `:127`, `:254`, `:266`, `:317`; `klantportaal/toets-klantmail.mjs:165`, `:178`, `:207`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `inloggen`, `keurTotp`, `keurWachtwoord`, `MAG` | `klantportaal/login.mjs:464`, `:57`, `:73`, `:107` |
| `wachtwoordRem`, `adresSleutel` | `klantportaal/inlogfout.mjs:24`, `klantportaal/inlogfout.mjs:11` |
| de `/auth/klant/`-tabel | `server.mjs:1356-1373` |
