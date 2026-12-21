# TPO-11 Bouwpoort: namen en nummers van migraties

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eerste stap van de keten keurt de map `migraties/`: elke bestandsnaam heeft de vaste vorm, elk nummer komt één keer voor, elk terugdraaiscript hoort bij een migratie.
- **Stand in v1:** aan; `node bouwpoort.mjs` is de eerste stap van `toets:bouw` (`package.json:17`).
- **Wie:** wie de keten of `node bouwpoort.mjs` draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de functie `keurMigraties` (`bouwpoort.mjs:19-34`) en het scriptdeel (`bouwpoort.mjs:59-65`, `bouwpoort.mjs:85-86`).
- **Regels:**
  - Een naam moet passen op `^\d{3,4}-[a-z0-9-]+\.sql$` (`bouwpoort.mjs:15`, `bouwpoort.mjs:22`). `db.mjs` leest alleen bestanden met dezelfde vorm (`db.mjs:45`); de melding zegt dat een andere naam anders stil wordt overgeslagen.
  - Het nummer is het getal aan het begin van de naam. Komt een nummer twee keer voor, dan is dat een fout met beide namen (`bouwpoort.mjs:23-25`).
  - Een bestand in `migraties/terug/` zonder migratie met precies dezelfde naam is een fout (`bouwpoort.mjs:27`).
  - Het script leest alleen bestanden in `migraties/`, geen mappen (`bouwpoort.mjs:62`). Daarnaast leest het alle namen in `migraties/terug/` (`bouwpoort.mjs:63`).
  - Bij een of meer fouten: een kruisje (teken U+2717) en dan `bouwpoort:` met de lijst en exitcode 1; anders een vinkje (teken U+2713) en dan `bouwpoort groen` (`bouwpoort.mjs:85-86`).
- **Gegevens:** leest de map `migraties/` en `migraties/terug/`.
- **Toets:** de zelftoets in het bestand (`bouwpoort.mjs:49-54`), zie [TPO-19](tpo-19-zelftoets-van-de-poorten.md).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `NAAM` | `bouwpoort.mjs:15` |
| `keurMigraties` | `bouwpoort.mjs:19-34` |
| Het scriptdeel voor migraties | `bouwpoort.mjs:59-65` |
| `migraties()` in de server | `db.mjs:43-49` |
