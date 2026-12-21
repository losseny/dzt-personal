# TPO-12 Bouwpoort: een terugdraaiscript of de regel geen-terug

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een migratie boven een vast nummer moet een terugdraaiscript hebben of een regel die zegt waarom dat niet kan.
- **Stand in v1:** aan in de code. De grens staat op `1659` (`bouwpoort.json:2`); het hoogste nummer in `migraties/` op het meetpunt is `1650` (eigen telling op 20 december 2026), dus de regel raakt op het meetpunt geen bestaande migratie.
- **Wie:** wie de keten of `node bouwpoort.mjs` draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `keurMigraties` (`bouwpoort.mjs:28-32`), met `vanaf` uit `bouwpoort.json` (`bouwpoort.mjs:65`).
- **Regels:**
  - Voor elke migratie met een nummer groter dan `terug_vanaf`: er staat een bestand met dezelfde naam in `migraties/terug/`, of in de migratie staat een regel die begint met `-- geen-terug:` gevolgd door tekst (`bouwpoort.mjs:29`).
  - Ontbreken beide, dan is dat een fout met de aanwijzing wat te doen (`bouwpoort.mjs:30`).
  - De poort kijkt niet naar de inhoud van het terugdraaiscript.
  - In `migraties/terug/` staan op het meetpunt 62 bestanden (eigen telling); die horen bij migraties onder de grens.
- **Gegevens:** leest `bouwpoort.json` (`terug_vanaf`), `migraties/` en `migraties/terug/`.
- **Toets:** de zelftoets in het bestand (`bouwpoort.mjs:50-54`).
- **Zekerheid:** `[gecontroleerd]`. Het terugdraaien zelf (`terugMigratie` in `db.mjs`, `uitrol.mjs terugmigratie`) hoort bij een andere module en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De regel op `vanaf` | `bouwpoort.mjs:28-32` |
| `terug_vanaf` | `bouwpoort.json:2` |
