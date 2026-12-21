# VND-01 De lijst Open opbouwen op de server

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server leest alle bronnen van Open tegelijk, maakt er één lijst van in groepen en geeft per rij wat het scherm nodig heeft om te tikken en te vegen. De lijst wordt een tijd bewaard; een schrijfactie op de server maakt hem oud.
- **Stand in v1:** aan; geen flag op de route (`vandaag/open.mjs:692-709`). Het scherm van Command is doorgestuurd (zie [VND-12](vnd-12-het-scherm-open-in-command.md)); de Home van het portaal leest de route met `?stil&kort=1` (`portaal/portaal.js:265`).
- **Wie:** alleen de eigenaar: `cc.eigenaar` en het e-mailadres gelijk aan `EIGENAAR`, anders 403 (`vandaag/open.mjs:640`). Het agent-account mag de route lezen (`server.mjs:380`) maar krijgt de rijen van DZT Regels niet (`vandaag/open.mjs:682-686`).
- **Schermen:** Open in Command (`app.js:7659`); het blad van het startscherm (`app.js:7334`); de Home van het portaal (`portaal/portaal.js:265`); de MCP-tools `open_lezen` en `dashboard_lezen` (`mcp-tools.mjs:101`, `mcp-tools.mjs:112`); de bundels (`server.mjs:1680`).
- **Routes, functie of taak:** `GET /api/open` (`vandaag/open.mjs:692`). Bouw: `leesBronnen` (`vandaag/open.mjs:521-554`) en `bouwOpen` (`vandaag/open.mjs:560-616`), aangesloten in `server.mjs:606-632` met `roep` (`server.mjs:608-614`).
- **Regels:**
  - De bronnen: ketens, todo, werklijst en de vragen uit DZT Mail, opvolgen, weken van de laatste acht weken, agenda en ritten vanaf maandag, de opener van het Kantoor, de tickets van team Service, de rust, wat Chief deed, wie het doet, de komende agenda, twijfel-uren, DZT Regels en facturen (`vandaag/open.mjs:524-547`). Welke bron bij de gebruiker past, beslist `past` op rechten (`server.mjs:625-626`).
  - Elke bron gaat met de eigen rechtencheck van zijn route (`server.mjs:606-614`). Een fout wordt `null` (niet gelezen), nooit leeg (`vandaag/open.mjs:531-547`, `server.mjs:613`).
  - Bewaartijd `CACHE_MS` = 150e3 ms (`vandaag/open.mjs:21`); één bouw tegelijk (`vandaag/open.mjs:669-676`).
  - `?vers` wacht op een lopende bouw en bouwt opnieuw (`vandaag/open.mjs:695`); `?stil` geeft meteen de laatste lijst en bouwt op de achtergrond als die ouder is dan `CACHE_MS`, of `null` als er nog nooit gebouwd is en er een bouw loopt (`vandaag/open.mjs:703-706`); `?kort` geeft alleen zaken en tickets met rang 0 of 1, zonder privé (`vandaag/open.mjs:680-681`, `vandaag/open.mjs:708`).
  - Na elke schrijfactie op de server wordt de lijst oud (`server.mjs:1613`, `server.mjs:1637`); de laatste lijst blijft voor `rijVan` (`vandaag/open.mjs:688-690`).
  - Het antwoord: `bijgewerkt`, `vandaag`, `nu` (het aantal rijen in Nu), `volgende`, `gelezen`, `oud`, `gedaan` en `groepen` (`vandaag/open.mjs:614-615`). `oud` noemt een bron die na een fout de vorige lezing gaf, na 10 minuten (stappen, deals, tickets) of 5 minuten (taken) (`vandaag/open.mjs:610-613`).
- **Gegevens:** leest via andere routes; zelf `linear_stil`, `open_rust`, `open_kern`, `mail_drafts`, `mail_actie`, `mail_bak`, `audit_event`, `kantoor_bericht`, `klant`, `uur`, `gebruiker`, `mail_threads`, `mail_messages`, `mail_weging`, `mailboxes` (zie [gegevens](../../gegevens.md)).
- **Toets:** `vandaag/toets.mjs:812` (fase 2: `GET /api/open`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakOpenRoutes`, `bouw`, `kortOpen`, `zonderRegels` | `vandaag/open.mjs:639`, `vandaag/open.mjs:669`, `vandaag/open.mjs:680`, `vandaag/open.mjs:682` |
| `leesBronnen`, `bouwOpen` | `vandaag/open.mjs:521`, `vandaag/open.mjs:560` |
| Aansluiting en `roep` | `server.mjs:606-632` |
