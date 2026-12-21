# KPO-39 Herstelcodes

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het instellen en bij MFA aan krijgt de klant tien herstelcodes; elk werkt één keer in plaats van de code uit de app. In Sign-in settings ziet hij hoeveel er over zijn en maakt hij nieuwe (de oude vervallen).
- **Stand in v1:** achter de flag `klantportaal`.
- **Wie:** het account zelf.
- **Schermen:** inlogpagina, link "Use a recovery code instead" (`klantportaal/login.html:55-56`, `klantportaal/login.js:240-246`); Sign-in settings, Recovery codes (`klantportaal/login.js:125-127`, `klantportaal/login.js:176-182`).
- **Routes, functie of taak:** `POST /auth/klant/in` met `herstel` (`klantportaal/login.mjs:484`, `klantportaal/login.mjs:495-496`); `POST /auth/klant/mailcode` met `herstel` (`klantportaal/login.mjs:365-367`); `POST /auth/klant/herstelcodes` (`server.mjs:1361`, `klantportaal/login.mjs:623-631`); `herstelcodesMaken` (`klantportaal/login.mjs:153-158`).
- **Regels:** 16 tekens uit 32 zonder tekens die op elkaar lijken, getoond in groepen van vier; alleen de SHA-256 in de database (`klantportaal/login.mjs:94-98`, `klantportaal/login.mjs:156`). Kleine letters en streepjes mogen bij invoer (`klantportaal/login.mjs:97`). Alleen geprobeerd na een goed wachtwoord en zonder slot (`klantportaal/login.mjs:495`). Nieuwe codes vragen de huidige code uit de app (`klantportaal/login.mjs:625`). Audit `klantlogin.herstelcode` bij gebruik, `klantlogin.herstelcodes` bij nieuwe (`klantportaal/login.mjs:507`, `klantportaal/login.mjs:627`).
- **Gegevens:** schrijft `klant_herstelcode`, `audit_event`.
- **Toets:** `klantportaal/toets-login.mjs:100`, `klantportaal/toets-login.mjs:140`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herstelcodesMaken`, `herstelcodesNieuw`, `normHerstel` | `klantportaal/login.mjs:153`, `:623`, `:97` |
