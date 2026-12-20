# URN-13 Tarieven per uur

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** kosttarieven per medewerker en verkooptarieven per project of per project en taak, in centen per uur met een ingangsdatum. Alleen toevoegen.
- **Wie:** lezen met `tarief.lezen`, toevoegen met `tarief.schrijven`.
- **Schermen:** Command, scherm Tarieven (`app.js:1607-1645`) en de tab Tarieven onder Instellingen (`app.js:3128`).
- **Routes, functie of taak:** `GET /api/tarieven` (`uren.mjs:913-920`), `POST /api/tarieven` (`uren.mjs:921-932`).
- **Regels:** soort `kost` vraagt een medewerker en geen project of taak; soort `verkoop` vraagt een project en optioneel een taak (`uren.mjs:926-927`). Het bedrag is een tekst van hele centen (`uren.mjs:924`). De database weigert wijzigen en wissen (`migraties/009-uren-week.sql:63`, `migraties/009-uren-week.sql:76`). Audit `tarief.toegevoegd` (`uren.mjs:930`). Het tarief komt pas op een regel bij goedkeuren (URN-09).
- **Gegevens:** schrijft `tarief`; leest `gebruiker`, `project`, `klant`, `taak`.
- **Toets:** `toets.mjs:545`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/tarieven'`, `'POST /api/tarieven'`, `toonTarieven` | `uren.mjs:913`, `uren.mjs:921`, `app.js:1607` |
