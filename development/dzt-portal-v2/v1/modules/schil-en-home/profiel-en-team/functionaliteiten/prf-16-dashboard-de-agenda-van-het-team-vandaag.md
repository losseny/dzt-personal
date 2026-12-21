# PRF-16 Dashboard: de agenda van het team vandaag

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naast de tickets staan de zakelijke afspraken van vandaag van het hele team: wie, van wanneer tot wanneer en of het op locatie is. Geen titel en geen plek.
- **Stand in v1:** aan; geen flag (`kantoorscherm/routes.mjs:121`). `[gecontroleerd]`.
- **Wie:** wie `magDashboard` doorlaat: de rol `kantoorscherm`, de eigenaar, of iemand uit de eigen kring die geen stagiair is en het recht `werk.gebruiken` heeft; nooit de agent (`kantoorscherm/routes.mjs:60`). Ieder ander krijgt 404 (`kantoorscherm/routes.mjs:127`).
- **Schermen:** `/dashboard`, het vlak Agenda vandaag (`kantoorscherm/scherm.html:61`, `kantoorscherm/scherm.js:55-64`).
- **Routes, functie of taak:** `GET /api/dashboard`, het veld `agenda`; `leesTeamVandaag` (`kantoorscherm/routes.mjs:90-100`); `agendaVoorScherm` (`kantoorscherm/routes.mjs:52-56`).
- **Regels:** Voor ieder uit de eigen kring wordt de agenda van vandaag gelezen; hij telt alleen als het adres van de agenda gelijk is aan dat van de persoon (`kantoorscherm/routes.mjs:93-95`). Alleen de zakelijke afspraken volgens `zakelijkeAfspraken` (PRF-07) van vandaag, met voornaam, begin, eind en `locatie` als ja of nee (`kantoorscherm/routes.mjs:53-55`). Zonder agendafunctie is `agenda` leeg (`null`) en toont het scherm dat de agenda niet te lezen is (`kantoorscherm/routes.mjs:121`, `kantoorscherm/scherm.js:56`). Het scherm toont alleen afspraken die nog niet voorbij zijn en markeert wat nu loopt (`kantoorscherm/scherm.js:58-61`).
- **Gegevens:** leest `gebruiker`; buiten de database de agenda van elke collega.
- **Toets:** `kantoorscherm/toets.mjs:86`.
- **Zekerheid:** `[gecontroleerd]`; de functie `agenda` die de server meegeeft (`server.mjs:939`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesTeamVandaag`, `agendaVoorScherm` | `kantoorscherm/routes.mjs:90`, `kantoorscherm/routes.mjs:52` |
| `agenda` in het scherm | `kantoorscherm/scherm.js:55` |
