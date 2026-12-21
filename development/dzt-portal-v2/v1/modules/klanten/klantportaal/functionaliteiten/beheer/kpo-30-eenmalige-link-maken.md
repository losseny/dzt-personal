# KPO-30 Een eenmalige link maken (uitnodigen of herstellen)

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar maakt voor een account een eenmalige link naar `/welkom#<token>`, zeven dagen geldig; hij geeft die zelf door. Een nieuwe link wist het wachtwoord, de code-app, passkeys, herstelcodes, bekende toestellen, mailcodes en alle sessies; zo werkt ook herstel.
- **Stand in v1:** aan; geen flag in de route. Zonder ingerichte klantlogin 503 (`klantportaal/routes.mjs:723`).
- **Wie:** alleen de eigenaar (`klantportaal/routes.mjs:722`); op de opdrachtregel ook `npm run login -- link` (KPO-32).
- **Schermen:** Command, klantkaart, knop Uitnodigen of Nieuwe link met de link en een knop Kopieer (`app.js:9181-9190`, `app.js:9193`).
- **Routes, functie of taak:** `POST /api/klanttoegang/:id/uitnodiging` (`klantportaal/routes.mjs:721-726`); `uitnodigen` (`klantportaal/login.mjs:282-298`).
- **Regels:** alleen een account dat zich mag aanmelden (`MAG`: een klant met toegang of iemand met toegang tot een app, nooit de agent) (`klantportaal/login.mjs:103-107`, `klantportaal/login.mjs:283-284`). Het token is 32 willekeurige bytes; in de database alleen de SHA-256 (`klantportaal/login.mjs:285-288`). Wist ook de teller van foute mailcodes (`klantportaal/login.mjs:295`). Nooit in een bon: het pad staat in de uitzondering van `muteer` (`server.mjs:1137`). Het token staat na `#` en het scherm haalt het meteen uit de adresbalk (`klantportaal/login.js:234-235`). Audit `klantlogin.uitnodiging` (`klantportaal/login.mjs:296`).
- **Gegevens:** schrijft `klant_login`, `sessie`, `klant_passkey`, `klant_herstelcode`, `klant_toestel`, `klant_mailcode`, `inlog_fout`, `audit_event`.
- **Toets:** `klantportaal/toets-login.mjs:68`, `klantportaal/toets-login.mjs:246`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanttoegang/:id/uitnodiging'`, `uitnodigen` | `klantportaal/routes.mjs:721`, `klantportaal/login.mjs:282` |
| `uitnodigen` (scherm) | `app.js:9181` |
