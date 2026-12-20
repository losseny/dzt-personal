# TPO-17 SQL-poort: wat een constante is

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de regel die bepaalt welke invoeging in SQL-tekst altijd mag: een naam in hoofdletters, eventueel met methodes en argumenten, zolang er in de argumenten geen vrije naam staat.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; onderdeel van [TPO-16](tpo-16-sql-poort-invoegingen-in-sql-keuren.md).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de functies `isConstante` (`sql-poort.mjs:69-82`) en `zonderTekst` (`sql-poort.mjs:49-65`).
- **Regels:**
  - De uitdrukking moet beginnen met een naam die past op `^[A-Z][A-Z0-9_]*` (`sql-poort.mjs:15`, `sql-poort.mjs:70-71`).
  - Wat erna komt, moet leeg zijn of met `.` of `(` beginnen (`sql-poort.mjs:73`).
  - Uit de rest valt eerst alle tekst weg: wat tussen enkele of dubbele aanhalingstekens staat wordt `0`; van een template literal blijven alleen de `${…}` over, die zelf ook worden gekeurd (`sql-poort.mjs:49-65`).
  - In wat overblijft mag elke naam alleen zijn: een naam achter een punt (een methode of veld), een naam geheel in hoofdletters, `true`, `false`, `null`, `undefined`, of een parameter van een pijlfunctie in de uitdrukking (`sql-poort.mjs:74-80`).
  - Elke andere naam maakt de uitdrukking geen constante (`sql-poort.mjs:79`).
  - Voorbeelden die de zelftoets als constante vastlegt: `KOL`, `VELDEN.join(', ')`, een `map` over een constante met alleen de eigen parameters. Voorbeelden die geen constante zijn: `kol`, `b.veld`, `KOL(b.veld)`, `KOL + invoer` (`sql-poort.mjs:104-106`).
  - De poort kijkt naar de schrijfwijze van de naam. Of de waarde van zo'n naam werkelijk vast is, controleert de code niet.
- **Gegevens:** geen.
- **Toets:** de zelftoets in het bestand (`sql-poort.mjs:104-108`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `NAAM` | `sql-poort.mjs:15` |
| `zonderTekst` | `sql-poort.mjs:49-65` |
| `isConstante` | `sql-poort.mjs:69-82` |
