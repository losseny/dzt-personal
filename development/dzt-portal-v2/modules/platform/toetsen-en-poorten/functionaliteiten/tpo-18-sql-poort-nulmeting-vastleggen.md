# TPO-18 SQL-poort: de nulmeting vastleggen

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met een vlag schrijft de SQL-poort de huidige telling van niet-constante invoegingen als nieuwe nulmeting.
- **Stand in v1:** aan.
- **Wie:** wie het commando draait in een werkmap; de code vraagt geen bevestiging.
- **Schermen:** geen scherm; `node sql-poort.mjs --vastleggen` (`sql-poort.mjs:7`).
- **Routes, functie of taak:** geen route; `sql-poort.mjs:114-117`.
- **Regels:**
  - Het hele bestand `sql-poort.json` wordt vervangen door de telling van nu: per bestand per uitdrukking een aantal, op naam gesorteerd (`sql-poort.mjs:115-116`).
  - Het script meldt het totaal aan invoegingen en het aantal bestanden (`sql-poort.mjs:117`). Er volgt geen vergelijking.
  - Het commentaar en `CLAUDE.md:17-18` zeggen: alleen voor een bewezen veilig geval en met de reden in de commit (`sql-poort.mjs:6-7`); de code dwingt dat niet af.
  - In de nulmeting staan de uitdrukkingen letterlijk uit de code. Op één plek staat daarin een voornaam (`sql-poort.json:20`, namen niet overgenomen).
- **Gegevens:** schrijft `sql-poort.json`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak `--vastleggen` | `sql-poort.mjs:114-117` |
| `LIJST` | `sql-poort.mjs:14` |
