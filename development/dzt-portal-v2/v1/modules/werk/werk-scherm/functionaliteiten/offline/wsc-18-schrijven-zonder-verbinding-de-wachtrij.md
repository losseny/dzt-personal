# WSC-18 Schrijven zonder verbinding: de wachtrij

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder verbinding kan de gebruiker vijf soorten wijzigingen toch doen: een foto bij een apparaat, een wijziging in de documentatie, een meeting, een projectnotitie en Delen naar DZT. Ze wachten op het toestel en het scherm toont de wijziging meteen in de kopie. Al het andere kan alleen met verbinding.
- **Stand in v1:** aan, zonder flag (`werk/offline.js:29-36`; CLAUDE.md "Werk offline: de wachtrij hersteld"). `[gecontroleerd]`.
- **Wie:** iedereen die de route mag; de wachtrij is per account (`werk/offline.js:284`).
- **Schermen:** de schermen van documentatie, notities, meetings en Delen; de lijst op Wacht op verbinding (WSC-21).
- **Routes, functie of taak:** `soortVan` (`werk/offline.js:29-36`): `POST /api/projectdocrij/:id/foto` (foto), `PUT /api/projectdocrij/:id` (doc), `POST /api/projectmeetings/:id` (meeting), `POST /api/projectnotities/:id` (notitie), `POST /api/gedeeld` (gedeeld). `OFFLINE.inRij` (`werk/offline.js:283-312`).
- **Regels:**
  - Een wijziging gaat de rij in als het toestel offline is, bij een netwerkfout, of als de aanmelding verlopen is (`werk/scherm.js:77`, `werk/scherm.js:89`, `werk/scherm.js:98`).
  - Een login of een nieuw wachtwoord wacht nooit: "Offline: een login of wachtwoord wijzigen kan alleen met verbinding" (`werk/offline.js:288`); `login` en `wachtwoord` gaan nooit mee in een wijziging (`werk/offline.js:57`).
  - Een documentatieregel bewaart alleen wat echt verandert, met de oude waarde als basis en de `row_version` die het scherm kende; verandert er niets, dan komt er geen item (`werk/offline.js:54-63`, `werk/offline.js:289-294`).
  - Het effect in de kopie: een gewijzigde regel krijgt `_wacht`; een foto telt op in `_wacht_fotos`; een meeting of notitie staat bovenaan de lijst met `door: 'jij'` (`werk/offline.js:294`, `werk/offline.js:298`, `werk/offline.js:303`, `werk/offline.js:307`).
  - Elk item houdt zijn `idempotency-key`, zodat opnieuw versturen niets dubbel maakt (`werk/offline.js:11-12`, `werk/offline.js:284`, `werk/offline.js:315`).
  - Het scherm krijgt `{ wacht: true }` als antwoord (`werk/offline.js:286`, `werk/offline.js:311`).
- **Gegevens:** IndexedDB `uit` (sleutel `nr`, oplopend), met `methode`, `pad`, `sleutel`, `soort`, `wie`, `stand`, `gemaakt`, `project`, `body` of `wijzig` en `basis` (`werk/offline.js:149`, `werk/offline.js:284`, `werk/offline.js:293`).
- **Toets:** `werk/toets-offline.mjs:13-21` (welke wijziging mag wachten), `werk/toets-offline.mjs:45-50` (het verschil).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `soortVan`, `verschil`, `inRij` | `werk/offline.js:29`, `werk/offline.js:54`, `werk/offline.js:283` |
