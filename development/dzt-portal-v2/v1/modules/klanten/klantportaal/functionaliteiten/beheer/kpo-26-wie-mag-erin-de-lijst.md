# KPO-26 Wie mag erin: de lijst van klantaccounts

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet per klant wie toegang heeft tot Mijn DZT, met de stand van de login (ingesteld, uitgenodigd, link verlopen, nog geen login) en of het account op slot staat. Zonder klant komt de lijst over alle klanten, met de klant erbij.
- **Stand in v1:** aan; geen flag in de route (`klantportaal/routes.mjs:661-675`). De klantkaart laadt de lijst samen met `GET /api/mijn` en toont zonder de flag `klantportaal` alleen een melding (`app.js:9171-9172`); de lijst in de instellingen van het portaal laadt los (`portaal/portaal.js:1907`).
- **Wie:** alleen de eigenaar (`klantportaal/routes.mjs:662`); de instellingen alleen met `ik.command` (`portaal/portaal.js:1902`).
- **Schermen:** Command, klantkaart, blok Mijn DZT (klantportaal), Wie mag erin (`app.js:9165-9205`, `app.js:9232`); portaal, Instellingen, Klanten in My DZT (`portaal/portaal.js:1903-1918`, `portaal/portaal.js:1932`).
- **Routes, functie of taak:** `GET /api/klanttoegang` met of zonder `?klant` (`klantportaal/routes.mjs:661-675`).
- **Regels:** de stand van de login: `actief` als er een wachtwoord is, `uitgenodigd` als de link nog geldt, `verlopen` als die verliep, anders `geen` (`klantportaal/routes.mjs:665`, `klantportaal/routes.mjs:670-672`). De lijst bevat naam, e-mail, actief en sinds (`klantportaal/routes.mjs:664`, `klantportaal/routes.mjs:671`).
- **Gegevens:** leest `klant_toegang`, `gebruiker`, `klant`, `klant_login`.
- **Toets:** `klantportaal/toets.mjs:142`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/klanttoegang'` | `klantportaal/routes.mjs:661` |
| `klantPortaalBlok`, `persoon` | `app.js:9165`, `app.js:9191` |
| Klanten in My DZT | `portaal/portaal.js:1903` |
