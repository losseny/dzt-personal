# SVC-14 Sluiten en heropenen

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een ticket sluiten als Klaar, Dubbel of Geannuleerd met een interne opmerking in één venster, met 10 seconden Ongedaan; een gesloten ticket heropenen.
- **Stand in v1:** achter `werk` en `werk.schrijver`. `[gecontroleerd]`.
- **Wie:** wie het item mag wijzigen; een stagiair op een pooltaak krijgt Review in plaats van Klaar (`werk/routes.mjs:562`).
- **Schermen:** Sluiten en Heropenen in het detail, op de rij in Tickets en in Wie doet wat (`werk/scherm.js:1208-1220`, `werk/scherm.js:327`, `werk/scherm.js:3333`); het sluitvenster (`werk/scherm.js:1188-1207`). Een dev-item sluit zonder venster (`werk/scherm.js:1180`).
- **Routes, functie of taak:** `POST /api/werk/:id/sluit` (`werk/routes.mjs:549-564`) en `POST /api/werk/:id/heropen` (`werk/routes.mjs:565-572`), beide via `wijzig()`.
- **Regels:** wat al dicht is, blijft zoals het is met `al: true`, zonder tweede werklogregel (`werk/routes.mjs:551`). De opmerking hooguit 20000 tekens; ze komt in dezelfde transactie als de status, dus weigert de status, dan staat ook de opmerking er niet (`werk/routes.mjs:552-561`). Een ticket gaat pas op een dichte status met een interne opmerking sinds het openen of de laatste heropening; bij Klaar moet een regel "Gedaan:" met tekst erin staan (`werk/kern.mjs:30-43`, `werk/routes.mjs:181-182`). Het sjabloon "Gedaan / Status / Kennisbank" en de reden voor Dubbel en Geannuleerd zet het scherm; een onaangeraakt sjabloon gaat niet mee (`werk/scherm.js:1188`, `werk/scherm.js:1196`). Heropenen zet de status die de schil meegeeft (Ongedaan), anders Te doen, zonder eigenaar Triage (`werk/routes.mjs:568`); de gebeurtenis krijgt `heropend_door` (`werk/routes.mjs:570`). Een lopende timer loopt door (`werk/routes.mjs:546-547`). `klaar_op` zet een trigger (`migraties/1086-seizoen.sql:12-18`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`; audit `werkitem.opmerking` en `werkitem.gewijzigd`.
- **Toets:** `werk/toets-service.mjs` (sluiten en heropenen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/sluit'`, `'POST /api/werk/:id/heropen'` | `werk/routes.mjs:549`, `werk/routes.mjs:565` |
| `sluitOpmerkingOk`, `SLUIT_TEKSTEN_SQL`, `SLUIT_SJABLOON` | `werk/kern.mjs:36`, `werk/kern.mjs:40`, `werk/kern.mjs:35` |
| `sluitWerk`, `sluitBlad`, `sluitKnop` | `werk/scherm.js:1175`, `werk/scherm.js:1198`, `werk/scherm.js:1208` |
