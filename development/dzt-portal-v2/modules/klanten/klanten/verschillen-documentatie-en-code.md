# Klanten: verschillen tussen documentatie en code

**Module:** [Klanten](klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:1012-1013`: scherm `#klanten` (overzicht) en `#klant/<id>` (profiel), alleen lezen | `#klanten` stuurt op het portaal en vanaf `app.` door naar `/werk#klanten` (`app.js:8854`, `app.js:121`); de module schrijft wel: profiel, contact, technisch contact, samenvoegen, rapporten, zicht en HTML (`klanten/routes.mjs:383-411`, `klanten/documenten.mjs:60-91`, `klanten/team.mjs:266-294`) |
| Commentaar `klanten/routes.mjs:2-3`: klantprofielen en klantoverzicht, alleen lezen | Hetzelfde bestand heeft vier schrijfroutes (`klanten/routes.mjs:383`, `klanten/routes.mjs:392`, `klanten/routes.mjs:399`, `klanten/routes.mjs:406`) |
| Commentaar `klanten/team.mjs:13`: alleen lezen, er wordt nergens heen geschreven | `POST /api/werkklant/:id/documentzicht` en `POST /api/werkklant/:id/documenthtml` schrijven in `klant_document` (`klanten/team.mjs:270`, `klanten/team.mjs:288`) |
| Commentaar `klanten/documenten.mjs:3-4` en `migraties/1021-klant-document.sql:5`: de PDF is de waarheid en blijft ongewijzigd, geen versies | Na bewerken als webpagina wordt de PDF opnieuw gemaakt en de vorige HTML bewaard in `klant_document_versie` (`klanten/team.mjs:287-291`) |
| Commentaar `klanten/documenten.mjs:7` en `CLAUDE.md:2063`: erin en eruit alleen de eigenaar | Het team met `werk.gebruiken` mag de inhoud van een rapport uit HTML wijzigen (`klanten/team.mjs:32`, `klanten/team.mjs:284`) |
| `CLAUDE.md:2063`: lezen iedereen met een account, nooit de agent | Sinds migratie 1430 ziet een vertrouwelijk rapport alleen de eigenaar en de projectleider (`klanten/documenten.mjs:45`); het commentaar `klanten/documenten.mjs:6` noemt dat niet, `klanten/documenten.mjs:39-43` wel |
| `CLAUDE.md:2004`: nog geen invulscherm in het portaal | Het vinkje technisch contact staat op de klantkaart van het portaal (`werk/scherm.js:799-803`); voor de andere profielvelden is geen invulscherm gevonden |
| `CLAUDE.md:3604`: Nieuwe klant? aan direct na de uitrol van 1395 | De migratie zet `klant.signaal` op false en de schaduw op true (`migraties/1395-nieuwe-klant-signaal.sql:15-18`); de stand in productie is `[onbekend]` |
| `CLAUDE.md:1020-1022`: de bronnen zijn DZT Uren en Notion met de leessleutel | Met `crm.postgres` aan komen de vier bronnen uit PostgreSQL (`koppeling.mjs:44`); `CLAUDE.md:1985-2009` beschrijft dat, de oudere sectie is niet bijgewerkt |
| Commentaar `klanten/kern.mjs:4`: Pipeline via `opvolgen/kern` | De kansen komen sinds 15 november 2026 uit de database (`klanten/routes.mjs:58-62`); `BRONNEN.deal` staat nog in `klanten/kern.mjs:12` |
| Commentaar `klanten/team.mjs:7`: een stagiair ziet een klant waar hij zelf een open ticket of taak heeft | Ook de integrator van zo'n klant (`klanten/team.mjs:73`, `klanten/team.mjs:80-81`); het commentaar op `klanten/team.mjs:73` zegt dat wel |
| Commentaar `app.js:8805`: zelfde regel als `voorstelUit` op de server | De kopie in `app.js` kent de uitzondering voor checklist niet en leest geen pad (`app.js:8807-8809` tegenover `klanten/documenten.mjs:20`, `klanten/documenten.mjs:24`) |

Niet als verschil gevonden in de gelezen secties: de rechten per onderdeel van het profiel, de agendaperiode, de regel voor mail zonder gok en de inkoop komen op de gelezen punten overeen met `CLAUDE.md:1009-1036`.
