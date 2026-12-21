# KTM-28 Idee als privé notitie

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** begint een bericht aan Chief met "idee:", dan wordt het een privé notitie met "Idee: …" als titel. Geen model.
- **Stand in v1:** aan als `intern` is aangesloten (`kantoor/routes.mjs:638`, `server.mjs:605`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** het gesprek met Chief.
- **Routes, functie of taak:** `POST /api/kantoor {medewerker: 'chef', tekst: 'idee: …'}` (`kantoor/routes.mjs:637-638`); `idee` (`kantoor/routes.mjs:244-252`); de notitie via `POST /api/notities` in het proces (module Notities).
- **Regels:** het patroon `IDEE` (`kantoor/routes.mjs:32`). Titel hooguit 80 tekens van de eerste regel (`kantoor/routes.mjs:246`). Het bericht staat privé in het gesprek en gaat nooit als geschiedenis naar het model (`kantoor/routes.mjs:247`). Niet bij Zoek uit of Aanpassen (`kantoor/routes.mjs:638`). In het log alleen de id (`kantoor/routes.mjs:250`).
- **Gegevens:** schrijft `kantoor_bericht`; via de route `notitie`.
- **Toets:** geen toets gevonden in de gelezen kopregels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `idee`, `IDEE` | `kantoor/routes.mjs:244`, `kantoor/routes.mjs:32` |
