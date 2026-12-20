# TPO-09 Het sjabloon van gemigreerde databases

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de migraties draaien één keer per stand van de map `migraties/` en per dag in een sjabloondatabase. Elke toetsdatabase is daar een kopie van, zodat een toets niet alle migraties opnieuw hoeft te draaien.
- **Stand in v1:** aan; uit te zetten per aanroep met `{ leeg: true }` of voor het hele proces met `UREN_TOETS_SJABLOON=uit` (`toetsdb.mjs:94`).
- **Wie:** elk script dat `toetsDatabase` aanroept.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de functie `sjabloon(su)` (`toetsdb.mjs:64-91`), het gebruik in `toetsDatabase` (`toetsdb.mjs:113-117`) en het deel van `migreer` dat een kopie herkent (`db.mjs:98-103`, `db.mjs:108`).
- **Regels:**
  - De sleutel is de eerste 12 tekens van de sha256 over de datum van vandaag in Nederlandse tijd en van elke migratie het nummer en de hash (`toetsdb.mjs:67-68`).
  - Het script zoekt een database met de naam `sjabloon_<sleutel>_…` waarop verbinden uit staat en neemt de laatste op naam (`toetsdb.mjs:69-70`).
  - Is er geen, dan bouwt het er een achter een advisory lock op `hashtext('toets_sjabloon')`; na het slot kijkt het nog een keer of een ander hem intussen bouwde (`toetsdb.mjs:73`, `toetsdb.mjs:76`).
  - Bouwen: een database `sjabloon_bouw_<proces-id>_<milliseconden>` van `dzt_uren_eigenaar`, daarin `migreer`, daarna alle rijen van `schema_migratie` op `toegepast_op = 'epoch'` (`toetsdb.mjs:74`, `toetsdb.mjs:77-82`).
  - Daarna gaat verbinden uit en krijgt de database de naam `sjabloon_<sleutel>_<milliseconden>` (`toetsdb.mjs:83-85`).
  - Mislukt het bouwen, dan gaat de bouwdatabase weg en gaat de fout door (`toetsdb.mjs:87-89`). `toetsDatabase` vangt die fout, schrijft `toetsdb: geen sjabloon, een lege database (…)` en maakt een lege database (`toetsdb.mjs:114`).
  - Mislukt het kopiëren van het sjabloon, dan maakt `toetsDatabase` alsnog een lege database (`toetsdb.mjs:116-117`).
  - Een sjabloon wordt alleen gebruikt als de eigenaar `dzt_uren_eigenaar` is (`toetsdb.mjs:113`).
  - In een database waarvan de naam met `toets_` begint, zet `migreer` de rijen met `toegepast_op = 'epoch'` op het tijdstip van nu en geeft het die migraties één keer terug als nieuw toegepast (`db.mjs:100-103`, `db.mjs:108`).
  - De hoofdtoets vraagt een lege database, omdat hij `migreer` zelf toetst vanaf een oude stand (`toets.mjs:15`).
- **Gegevens:** leest en schrijft `schema_migratie` in de sjabloondatabase en in de kopie; leest de catalogus `pg_database`.
- **Toets:** geen toets gevonden die het sjabloon zelf toetst; de toetsen die `migreer` aanroepen op een kopie leunen erop.
- **Zekerheid:** `[gecontroleerd]`. `migreer` is alleen gelezen op `db.mjs:85-112`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sjabloon` | `toetsdb.mjs:64-91` |
| De sleutel | `toetsdb.mjs:67-68` |
| De keuze voor een sjabloon of leeg | `toetsdb.mjs:113-117` |
| `uitSjabloon` in `migreer` | `db.mjs:98-103`, `db.mjs:108` |
