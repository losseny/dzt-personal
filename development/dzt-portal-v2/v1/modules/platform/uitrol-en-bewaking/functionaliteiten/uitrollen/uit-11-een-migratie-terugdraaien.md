# UIT-11 Een migratie terugdraaien

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `uitrol.mjs terugmigratie <nr>` draait de laatst toegepaste migratie terug met het script uit `migraties/terug/`. Zonder `--ja` toont het alleen de database, de laatste migratie en wat er zou gebeuren.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft; achter het slot in de gewone vorm, dus in de productiemap of elders met `UREN_PG` (`uitrol.mjs:156`).
- **Schermen:** geen scherm; `npm run terugmigratie -- <nr> [--ja]` (`package.json:15`).
- **Routes, functie of taak:** geen route; de opdracht in `main` (`uitrol.mjs:155-171`); het terugdraaien zelf is `terugMigratie` in `db.mjs:68-83` (module datamodel).
- **Regels:**
  - Het nummer moet een geheel getal zijn, anders exitcode 2 (`uitrol.mjs:157-158`).
  - De migratie moet bestaan en een bestand met dezelfde naam in `migraties/terug/` hebben, anders "niets gedaan" (`uitrol.mjs:160-161`).
  - De verbinding is die van de eigenaar-rol met één verbinding (`uitrol.mjs:162`).
  - `terugMigratie` weigert als het nummer niet de laatste rij in `schema_migratie` is; het script en het wissen van de rij lopen in één transactie (`db.mjs:76-82`).
  - De melding zonder `--ja` zegt dat daarna ook de code terug moet, omdat de volgende start de migratie anders opnieuw toepast (`uitrol.mjs:166`).
- **Gegevens:** leest en schrijft `schema_migratie`; verder wat het terugdraaiscript raakt.
- **Toets:** geen toets gevonden in de toetsbestanden van deze module; `terugMigratie` zelf hoort bij de module datamodel `[onbekend]` of die daar getoetst is.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `terugmigratie` in `main` | `uitrol.mjs:155-171` |
| `terugMigratie`, `migraties` | `db.mjs:68`, `db.mjs:43` |
