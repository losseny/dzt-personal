# Projecten: offline en toestellen

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Het mechanisme (kopie, wachtrij, servicewerker) hoort bij de module Werk-scherm (`werk/offline.js`, `werk/sw.js`); hier staat alleen wat Projecten ervan gebruikt. `werk/offline.js` is niet helemaal gelezen.

- **Een project op het toestel.** De knop Offline beschikbaar onder Meer op de projectpagina bewaart het project (`offlineKnop`, `werk/scherm.js:131-140`, `werk/scherm.js:2223`; `OFFLINE.bewaarProject`, `werk/offline.js:382`). Op het toestel mogen alleen `GET /api/werkprojecten/:id`, de documentatie, de tekeningen, de projectnotities en de meetings van dat project staan, nooit iets met wachtwoord (`werk/offline.js:37`, `werk/offline.js:42`). Het scherm zegt "tot 14 dagen na de laatste keer met verbinding" (`werk/scherm.js:135`).
- **Wat kan wachten.** Van deze module alleen een nieuwe projectnotitie (`POST /api/projectnotities/:id`) en een meetingstuk (`POST /api/projectmeetings/:id`) (`werk/offline.js:29-35`). Taken, fases en het log vragen verbinding. Toepassen en bewerken van een notitie weigert het scherm zonder verbinding (`werk/scherm.js:4006`, `werk/scherm.js:4045`).
- **De tijd van schrijven.** Uit de wachtrij komt de tijd van schrijven mee (kop `x-dzt-geschreven`); de server neemt hem alleen tussen 14 dagen terug en nu (`server.mjs:1121-1123`). De projectnotitie en de meeting gebruiken hem als `gemaakt` en in de kop van het meetingblok; de grens van 50 per dag telt op `ontvangen`, dat de server zet (`werk/projectnotitie.mjs:136-143`, `werk/projectnotitie.mjs:191`, `migraties/1193-offline-ontvangen.sql:7-9`).
- **Een verzoek van een ander account.** Een wachtrij die op een ander account geschreven is, geeft 409 (`server.mjs:1142-1145`).
- **Verplaatst (21 december 2026).** Dat de overdracht verbinding vraagt en dat de open updatevragen (`GET /api/werkupdates`) in de lijst staan die altijd bewaard mag worden (`werk/offline.js:40`), hoort met `werk/overleg.mjs` bij Service; zie [koppelingen van Service](../service/koppelingen.md) (rij Werk-scherm).
- **Botsingen.** Wat er gebeurt als een wachtende notitie na herstel een ander antwoord krijgt, staat in `werk/offline.js` en is niet gelezen `[onbekend]`.
