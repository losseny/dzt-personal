# KPO-42 De sessie van Mijn DZT en afmelden

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na het aanmelden staat een sessiecookie in de browser. Op `mijn.` telt alleen deze eigen login: geen Google, geen Access, niet lokaal. Afmelden haalt de sessie van dit apparaat weg.
- **Stand in v1:** de sessie: aan op de host `mijn.` (`server.mjs:1484-1485`); afmelden werkt ook met de flag `klantportaal` uit (`server.mjs:1366`).
- **Wie:** het account zelf.
- **Schermen:** Sign out in het menu van het portaal (`klantportaal/scherm.js:90-92`), op de inlogpagina (`klantportaal/login.html:118`) en in de wizard (`klantportaal/login.js:102`).
- **Routes, functie of taak:** `sessie` (`klantportaal/login.mjs:659-668`); `sessieMaken` (`klantportaal/login.mjs:143-148`); `POST /auth/klant/uit` en `uit` (`server.mjs:1366`, `klantportaal/login.mjs:671-675`).
- **Regels:** het cookie heet `__Host-dzt_klant`, HttpOnly, SameSite=Lax, Secure, 30 dagen; op `mijn.` altijd als veilig behandeld (`klantportaal/login.mjs:88-89`, `klantportaal/login.mjs:147`, `server.mjs:1319`). In `sessie` alleen de SHA-256, met IP, apparaat en het adres `mijn.dztechnologies.dev` (`klantportaal/login.mjs:143-146`). De sessie loopt 7 dagen glijdend en hooguit 30; verlengen hooguit eens per 5 minuten (`klantportaal/login.mjs:145`, `klantportaal/login.mjs:662`, `klantportaal/login.mjs:666`). Voor het portaal zelf geldt de sessie alleen voor een actief klantaccount met toegang en met MFA klaar; voor de login (Security, een app) ook het team met toegang tot een app (`klantportaal/login.mjs:658`, `klantportaal/login.mjs:664`). Een sessie van `mijn.` telt op geen ander adres (`migraties/1213-klant-login.sql:21-23`). Zonder sessie geeft een pagina op `mijn.` de inlogpagina met 401 (`server.mjs:1492`). Afmelden wist ook de offertepagina's in de cache van het toestel (`klantportaal/login.js:15-19`). Verlopen sessies ruimt de taak `opruimen` op (`achtergrond.mjs:272`, `server.mjs:2208`).
- **Gegevens:** schrijft en leest `sessie`.
- **Toets:** `klantportaal/toets-login.mjs:109`, `klantportaal/toets-login.mjs:242`; `klantportaal/toets.mjs:277`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sessie`, `sessieMaken`, `uit`, `KLANT_KOEK` | `klantportaal/login.mjs:659`, `:143`, `:671`, `:88` |
| identiteit op `mijn.` | `server.mjs:1485` |
