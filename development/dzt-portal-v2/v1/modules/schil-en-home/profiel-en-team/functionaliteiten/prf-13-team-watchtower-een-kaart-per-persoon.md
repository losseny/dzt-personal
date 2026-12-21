# PRF-13 Team (watchtower): een kaart per persoon

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar en een begeleider zien per persoon hoe zijn dag en week ervoor staan: het dagplan, het doel, de voortgang in Learning, de uren van de week per dag, ongelezen nieuws en signalen over open werk. Alleen lezen.
- **Stand in v1:** de route is aan, zonder flag (`team/jedag.mjs:163-180`). Het scherm is doorgestuurd: op het portaal opent `#team` van Command het adres `/#team` (`app.js:121`, `app.js:389-390`); dat is de lijst met profielen van PRF-05; `app.dztechnologies.dev` stuurt door naar het portaal (`app.js:136-143`, `app.js:6478`). In `portaal/portaal.js` is geen aanroep van `/api/team` gevonden. `[gecontroleerd]`.
- **Wie:** de eigenaar ziet iedereen die actief is behalve de rollen `agent` en `kantoorscherm` en zichzelf; een begeleider ziet alleen wie hem in `learning.profiel` als begeleider heeft; ieder ander krijgt 404 (`team/jedag.mjs:132-133`, `team/jedag.mjs:165`, `team/jedag.mjs:171-173`). Het recht staat in de code en niet in `rol_permissie` (`team/jedag.mjs:131`). `GET /api/ik` geeft `watchtower: true` mee (`server.mjs:675`).
- **Schermen:** Command, `#team` en `#team/<id>` (`toonTeam`, `app.js:1499-1524`; `teamPersoon`, `app.js:1527-1570`); het menu toont Team alleen met `watchtower` (`app.js:240`, `app.js:551`).
- **Routes, functie of taak:** `GET /api/team` (`team/jedag.mjs:163-180`); `kaart` (`team/jedag.mjs:140-156`); `magTeam` (`team/jedag.mjs:132-133`).
- **Regels:** Per persoon: het plan (voor een stagiair het dagplan uit Learning als er een startdatum is; anders zijn tickets, de triage en de melding) (`team/jedag.mjs:143`); het doel; Learning met aantallen, open opdrachten, de laatste inlevering met status en tijd en waar hij vastloopt (`team/jedag.mjs:144-145`, `team/jedag.mjs:154`); de uren van deze week met de weekstatus, de norm uit `gebruiker.uren_week` en de minuten per werkdag (`team/jedag.mjs:146-151`, `team/jedag.mjs:155`); het aantal ongelezen berichten en wanneer hij voor het laatst iets las (`team/jedag.mjs:152`, `team/jedag.mjs:155`); het open werk per persoon met `open`, `over`, `stil` en `zonder_datum` (`team/jedag.mjs:169`, `team/jedag.mjs:177`). De watchtower leest geen agenda en toont geen klanten (`team/jedag.mjs:142`, `team/jedag.mjs:174-175`). De gegevens van Learning komen via `GET /api/learningstatus` in het proces (`server.mjs:642`, `team/jedag.mjs:167`). Het scherm sorteert wie aandacht vraagt vooraan (`app.js:1497`, `app.js:1509`) en biedt op de pagina van een persoon het zetten van een doel (PRF-12, `app.js:1546-1548`) en voor een stagiair knoppen van Learning (`app.js:1554-1556`).
- **Gegevens:** leest `gebruiker`, `learning.profiel`, `uur`, `uur_week`, `learning.nieuws_gelezen`, `learning.dagtaak`, `learning.doel`, `klant`.
- **Toets:** `learning/toets.mjs:1176-1195`.
- **Zekerheid:** `[gecontroleerd]`; `dagplan`, `leesOpenWerk`, `perPersoon` en de route `GET /api/learningstatus` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/team'`, `kaart`, `magTeam` | `team/jedag.mjs:163`, `team/jedag.mjs:140`, `team/jedag.mjs:132` |
| `toonTeam`, `teamPersoon`, `teamSignalen` | `app.js:1499`, `app.js:1527`, `app.js:1466` |
| `portaalPlek` (doorsturen) | `app.js:117` |
| `watchtower` in `GET /api/ik` | `server.mjs:675` |
