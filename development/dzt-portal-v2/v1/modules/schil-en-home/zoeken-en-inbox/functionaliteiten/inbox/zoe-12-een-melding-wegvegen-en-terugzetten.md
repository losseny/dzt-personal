# ZOE-12 Een melding wegvegen en terugzetten

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker haalt één melding uit zijn eigen inbox en kan dat direct ongedaan maken. Het werk waar de melding over gaat, verandert niet.
- **Stand in v1:** aan (kolom `weg` uit `migraties/1195-inbox-weg.sql:4`).
- **Wie:** elk aangemeld account behalve de agent; alleen de eigen regels (`inbox/routes.mjs:37`, `inbox/routes.mjs:58-59`).
- **Schermen:** het venster van het belletje: naar rechts vegen op de telefoon (`inbox/inbox.js:142-166`), de Delete-toets op een regel (`inbox/inbox.js:330`) en de knop Weg in de regel (`inbox/inbox.js:244`).
- **Routes, functie of taak:** `POST /api/inbox` met `{ weg: id }` of `{ terug: id }` (`inbox/routes.mjs:55-62`); in het scherm `wegVegen` (`inbox/inbox.js:167-176`) en `veegbaar` (`inbox/inbox.js:142`).
- **Regels:**
  - Het lichaam bevat precies één sleutel en het id bestaat uit 1 tot 15 cijfers, anders 400 "weg of terug met een id" (`inbox/routes.mjs:56-57`).
  - `weg` zet `weg = now()` op een eigen regel die nog niet weg is; `terug` zet `weg = NULL` op een eigen regel die weg is. Raakt de update geen rij, dan 404 (`inbox/routes.mjs:58-60`).
  - `gelezen` blijft zoals het was, zodat terugzetten precies de oude toestand geeft (`inbox/routes.mjs:34`).
  - Vegen: een beweging wordt vegen na meer dan 10 pixels opzij die groter is dan de beweging omhoog of omlaag; loslaten voorbij 35 procent van de breedte van de regel haalt hem weg, anders schuift hij terug (`inbox/inbox.js:148-160`).
  - Het scherm haalt de regel eerst uit de lijst en past de tellers aan; mislukt de aanroep, dan komt de melding "Verwijderen lukte niet; hij staat er weer." en wordt de lijst opnieuw gehaald (`inbox/inbox.js:169-174`).
  - Na het wegvegen toont het scherm "Melding verwijderd" met de knop Ongedaan; die stuurt `{ terug: id }` (`inbox/inbox.js:175`).
  - Na het wegvegen gaat de focus naar de volgende of vorige regel, anders naar de sluitknop (`inbox/inbox.js:168`, `inbox/inbox.js:172`).
- **Gegevens:** schrijft `inbox.weg`. De index `inbox_zichtbaar` dekt de regels die niet weg zijn (`migraties/1195-inbox-weg.sql:5`).
- **Toets:** `inbox/toets.mjs` (regels 112-123; de migratie heen en terug: regel 257).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `weg` en `terug` van de route | `inbox/routes.mjs:55-62` |
| `veegbaar` | `inbox/inbox.js:142` |
| `wegVegen` | `inbox/inbox.js:167` |
| `toast` met knop | `dzt-schil.js:82` |
| Kolom en index | `migraties/1195-inbox-weg.sql:4-5` |
