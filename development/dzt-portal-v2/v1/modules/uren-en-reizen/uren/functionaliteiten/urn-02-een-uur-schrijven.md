# URN-02 Een uur schrijven

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één nieuwe urenregel op een datum, een project en een taak, met duur in minuten, een notitie en een kwalificatie.
- **Stand in v1:** aan; geen flag in de code van de route (`server.mjs:699-707`) of van `uurInvoer` (`uren.mjs:47-66`). Het venster Uren schrijven staat in Command op het scherm `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** `uur.eigen` of `uur.alle.schrijven` voor zichzelf; `uur.alle.schrijven` voor een ander.
- **Schermen:** Command (venster Uren schrijven, `app.js:912`); alle andere schrijfwegen roepen deze route of `uurInvoer` aan (Uren-app, import, timer, automaten, MCP, Werk, Mail).
- **Routes, functie of taak:** `POST /api/uren` (`server.mjs:699-707`).
- **Regels:** de keuring staat in `uurInvoer` (`uren.mjs:47-66`): geldige datum (`uren.mjs:48`); duur in hele minuten van 1 tot 1440 (`uren.mjs:15`, `uren.mjs:49`); project en taak verplicht (`uren.mjs:50`); notitie hooguit 2000 tekens (`uren.mjs:51`); de taak hoort actief bij een actief project (`uren.mjs:53-55`); zonder opgegeven kwalificatie volgt die uit project en taak, `factureerbaar` kan alleen als project en taak factureerbaar zijn (`uren.mjs:56-57`); de week van die medewerker is niet ingediend of goedgekeurd (`uren.mjs:61`, `uren.mjs:39-44`); samen met wat er al staat hooguit 1440 minuten op die dag (`uren.mjs:63-64`). Optioneel hangt `koppel` het uur aan een taak of ticket (URN-05, `server.mjs:703-704`). Audit `uur.aangemaakt` (`server.mjs:705`).
- **Gegevens:** schrijft `uur`; leest `project`, `project_taak`, `uur_week`; schrijft via `koppelTaak` `projectstap_uur` of `werk_uur`.
- **Toets:** `toets.mjs:453` (weekroute), `toets.mjs:267` (24 uur per dag).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/uren'`, `uurInvoer`, `weekOpen`, `weekSlot` | `server.mjs:699`, `uren.mjs:47`, `uren.mjs:39`, `uren.mjs:33` |
