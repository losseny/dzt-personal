# KPO-35 Het account instellen met de eenmalige link

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie de link opent, ziet zijn adres, een QR-code en de sleutel voor de code-app. Hij kiest een wachtwoord en vult de eerste code in; daarna is het account ingesteld, is hij aangemeld en krijgt hij tien herstelcodes te zien.
- **Stand in v1:** achter de flag `klantportaal` (`server.mjs:1367`).
- **Wie:** wie de link heeft.
- **Schermen:** `/welkom#<token>` (`server.mjs:1352`), formulier `#welkom` en het blok `#codes` (`klantportaal/login.html:90-110`, `klantportaal/login.js:309-321`, `klantportaal/login.js:216-222`).
- **Routes, functie of taak:** `POST /auth/klant/welkom` en `POST /auth/klant/instellen` (`server.mjs:1358`); `welkom` en `instellen` (`klantportaal/login.mjs:427-461`).
- **Regels:** het token is 43 tekens base64url; een onbekende of verlopen link geeft 410 met dezelfde tekst (`klantportaal/login.mjs:151`, `klantportaal/login.mjs:428-430`, `klantportaal/login.mjs:92`). Het geheim voor de code-app blijft hetzelfde bij opnieuw openen; het staat versleuteld in de database met de kluis, gebonden aan het account (`klantportaal/login.mjs:137-139`, `klantportaal/login.mjs:431-435`). Wachtwoord 12 tot 200 tekens en niet het e-mailadres (`klantportaal/login.mjs:78-85`). De QR-code is een SVG uit `uqr` met de naam `DZT Mijn Portaal` (`klantportaal/login.mjs:31`, `klantportaal/login.mjs:108`, `klantportaal/login.mjs:437-438`). Het token gaat alleen in de body mee en staat na `#`; de pagina krijgt `referrer-policy: no-referrer` (`klantportaal/login.js:234-235`, `server.mjs:1352`). Audit `klantlogin.ingesteld` (`klantportaal/login.mjs:457`).
- **Gegevens:** schrijft `klant_login`, `sessie`, `klant_herstelcode`, `audit_event`.
- **Toets:** `klantportaal/toets-login.mjs:87`, `klantportaal/toets-login.mjs:100`, `klantportaal/toets-login.mjs:273`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `welkom`, `instellen`, `wachtwoordFout` | `klantportaal/login.mjs:427`, `:442`, `:79` |
| `nieuwGeheim`, `totpCode` | `klantportaal/login.mjs:65`, `klantportaal/login.mjs:51` |
