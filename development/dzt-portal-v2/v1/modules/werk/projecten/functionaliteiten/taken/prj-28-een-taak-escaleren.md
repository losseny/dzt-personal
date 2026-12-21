# PRJ-28 Een taak escaleren

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een open taak met iemand erop op prioriteit 1 (urgent) zetten en die persoon een push sturen op zijn eigen toestellen, met een vaste tekst zonder klant of taak.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:1021`). De push gaat alleen als de server een VAPID-sleutel heeft (`werk/projecten.mjs:1032`).
- **Wie:** `werk.gebruiken`.
- **Schermen:** Werk, taakvenster, knop Escaleren met een bevestiging; na afloop zegt een melding wat er met de push gebeurde (`escaleerKnop`, `werk/scherm.js:4331-4344`).
- **Routes, functie of taak:** `POST /api/projectstappen/:id/escaleer` (`werk/projecten.mjs:1020-1036`), met `stuurEscalatie` (`werk/projecten.mjs:244-256`).
- **Regels:**
  - `row_version` klopt; het project is niet afgerond; de taak is niet klaar en heeft iemand (`werk/projecten.mjs:1024-1027`).
  - De prioriteit gaat altijd naar 1, met `geescaleerd_op` en `geescaleerd_door` (`werk/projecten.mjs:1029-1030`).
  - Geen push aan jezelf, niet als er vandaag al een was, niet in de stille uren (`stilUur`, `push.mjs`), niet zonder sleutel (`werk/projecten.mjs:1028`, `werk/projecten.mjs:1032-1033`). De ontvanger komt uit de taak; alleen niet-verlopen toestellen van een actief account (`werk/projecten.mjs:245-246`). Titel en tekst staan vast in `ESCALATIE`; de link opent het project op `projecten.dztechnologies.dev` (`werk/projecten.mjs:170-171`, `werk/projecten.mjs:250`).
  - Een verlopen toestel krijgt `verlopen`, een aangenomen `laatst_ok` (`werk/projecten.mjs:252-253`). Audit `projectstap.escaleer` met de uitkomst van de push en de oude prioriteit (`werk/projecten.mjs:1034`).
- **Gegevens:** schrijft `projectstap`, `push_toestel`, `project.row_version`, `audit_event`; leest `app_users`, `gebruiker`.
- **Toets:** `werk/toets.mjs:672`.
- **Zekerheid:** `[gecontroleerd]`; de tijden van `stilUur` staan in `push.mjs` en zijn niet gelezen (het scherm noemt 20:00-08:00, `werk/scherm.js:4332`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectstappen/:id/escaleer'`, `stuurEscalatie`, `ESCALATIE` | `werk/projecten.mjs:1020`, `werk/projecten.mjs:244`, `werk/projecten.mjs:170` |
| `escaleerKnop`, `PUSH_UITLEG` | `werk/scherm.js:4335`, `werk/scherm.js:4331` |
