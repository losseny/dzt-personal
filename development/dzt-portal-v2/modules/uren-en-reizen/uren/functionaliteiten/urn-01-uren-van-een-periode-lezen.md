# URN-01 Uren van een periode lezen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de urenregels in een periode, met klant, project, taak, duur, notitie, kwalificatie, weekstatus, bron, taakkoppeling en reiskoppeling.
- **Stand in v1:** aan; geen flag in de code van de route (`server.mjs:698`, `server.mjs:564-582`). Van de schermen is Command `#uren` doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** iedereen zijn eigen regels; met `uur.alle.lezen` die van een ander of van iedereen.
- **Schermen:** Command `#uren`; Uren-app Mijn week; ook de bron van `GET /api/rapport?csv`.
- **Routes, functie of taak:** `GET /api/uren?van=&tot=&gebruiker=` (`server.mjs:698`, functie `uren` op `server.mjs:564-582`).
- **Regels:** de periode is hooguit 400 dagen (`server.mjs:557-561`). `gebruiker=alle` of een ander id vraagt `uur.alle.lezen` (`server.mjs:567-570`). De kolommen `kosttarief_cent` en `verkooptarief_cent` komen alleen mee met `tarief.lezen` (`server.mjs:573`). De weekstatus komt uit `uur_week`; geen rij is `concept` (`server.mjs:576-579`). De taakkoppeling komt uit `KOPPEL_SQL` (`uren.mjs:98-99`).
- **Gegevens:** leest `uur`, `gebruiker`, `project`, `klant`, `taak`, `uur_week`, `projectstap_uur`, `projectstap`, `werk_uur`, `werkitem`.
- **Toets:** `toets.mjs:453` (AUTH-002 in de kop van het blok).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uren`, `periode` | `server.mjs:564`, `server.mjs:557` |
