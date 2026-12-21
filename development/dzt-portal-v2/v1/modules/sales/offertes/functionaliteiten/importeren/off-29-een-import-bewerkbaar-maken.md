# OFF-29 Een import bewerkbaar maken

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een geïmporteerd concept omzetten naar een gewone offerte van het portaal: vanaf dan zijn de velden te wijzigen en maakt de kit de
  PDF. Nummer, klant, regels en de eerdere vaste versies blijven; de geïmporteerde PDF blijft staan tot er een nieuwe wordt gemaakt. Er is geen
  weg terug.
- **Stand in v1:** aan (`sales.mjs:1066-1077`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:1070`).
- **Schermen:** knop Maak bewerkbaar in het detail van een import, met een bevestiging (`sales/schermen.js:955-958`).
- **Routes, functie of taak:** `POST /api/offertes/:id/bewerkbaar` (`sales.mjs:1069`).
- **Regels:** alleen een import (`sales.mjs:1072`) en alleen een concept; een verstuurde import eerst terug naar concept
  (`sales.mjs:1073`). De offerte krijgt `bron = 'portaal'`, `omgezet_op` en een lege controle (`sales.mjs:1074`). Zonder jaarreeks mag dat
  door de aangepaste regel op de tabel (`migraties/1294-offerte-hoofdstukken.sql:6-8`). Audit `offerte.bewerkbaar` (`sales.mjs:1075`).
- **Gegevens:** schrijft `offerte`.
- **Toets:** `toets-offerteimport.mjs:407`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/bewerkbaar'` | `sales.mjs:1069` |
| Regel `offerte_reeks` | `migraties/1294-offerte-hoofdstukken.sql:8` |
