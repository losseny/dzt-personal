# URN-38 Uren per project exporteren

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de uren op één project over een periode als CSV, zonder tarief, bedrag of factureerbaar.
- **Stand in v1:** aan; geen flag in de code van de route (`urenapp/routes.mjs:204-221`). `[gecontroleerd]`.
- **Wie:** met `uur.alle.lezen` iedereen op het project; de projectleider van dat project met `werk.gebruiken` ook; ieder ander alleen de eigen regels (`urenapp/routes.mjs:212`, `urenapp/routes.mjs:215`).
- **Schermen:** Uren-app, Rapport, keuze Uren per project exporteren (`urenapp/urenapp.js:1239-1243`).
- **Routes, functie of taak:** `GET /api/urenrapport?van=&tot=&project=` (`urenapp/routes.mjs:204-221`).
- **Regels:** een onbekend project geeft 404 (`urenapp/routes.mjs:210-211`). Kolommen: Datum, Medewerker, Project, Klant, Taak, Uren als decimaal, Uren als `u:mm`, Notitie (`urenapp/routes.mjs:217-218`). De notitie van een ander die op de privéregel `PRIVE` past blijft leeg (`urenapp/routes.mjs:219`).
- **Gegevens:** leest `uur`, `gebruiker`, `project`, `klant`, `taak`.
- **Toets:** `urenapp/toets.mjs:136`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/urenrapport'` (tak `project`) | `urenapp/routes.mjs:204` |
