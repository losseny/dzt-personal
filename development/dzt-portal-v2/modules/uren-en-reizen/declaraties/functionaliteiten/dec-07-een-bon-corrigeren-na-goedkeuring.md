# DEC-07 Een bon corrigeren na goedkeuring

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beoordelaar past een bon van een ander aan in een goedgekeurde week, met een reden; de stand voor en na komt in het logboek.
- **Stand in v1:** aan; geen flag (`declaraties.mjs:128-141`).
- **Wie:** `uur.goedkeuren`, nooit de eigen bon (`hulp.mjs:76`, `hulp.mjs:81`).
- **Schermen:** de knop Corrigeer in de tabel Bonnen van Ritten en bonnen, in Command en de Uren-app (`ritten/schermen.js:110`, `ritten/schermen.js:142`); het venster met omschrijving, betaald met, bedrag, btw en reden (`ritten/schermen.js:176-199`).
- **Routes, functie of taak:** `POST /api/declaraties/:id/correctie` (`declaraties.mjs:129`); `corrigeerbaar` (`hulp.mjs:74-87`).
- **Regels:**
  - Reden van 3 tot 300 tekens (`hulp.mjs:77`).
  - Alleen in een goedgekeurde week; anders past de medewerker het zelf aan (`hulp.mjs:82-83`).
  - Niet als de bon al in een salarisexport zit of op een niet-vrijgegeven factuurregel staat (`hulp.mjs:84-85`).
  - Niet als de bon in een bundel buiten de schaduw zit (`declaraties.mjs:131`).
  - Dezelfde keuring als bij inleveren; de datum blijft; wat niet wordt meegegeven, blijft zoals het was (`declaraties.mjs:132`).
  - Het bestand is niet te vervangen en `concept` verandert niet (`declaraties.mjs:133-135`).
  - Amex: los bij een ander bedrag of een andere betaalwijze en daarna opnieuw koppelen (`declaraties.mjs:134`, `declaraties.mjs:136`).
  - Daarna opnieuw beoordelen met deze bon (DEC-17, `declaraties.mjs:137`) en logboek `declaratie.gecorrigeerd` met reden, voor en na van bedrag, btw, betaald en project (`declaraties.mjs:138-139`).
  - Het scherm toont de knop alleen bij een bon van een ander zonder export (`ritten/schermen.js:110`); de rest bewaakt de server.
- **Gegevens:** schrijft `declaratie`, `audit_event`; leest `uur_week`, `factuur_regel`, `declaratie_bundel`.
- **Toets:** `toets.mjs:2210-2213`, `toets.mjs:2230`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/declaraties/:id/correctie` | `declaraties.mjs:129-141` |
| `corrigeerbaar` | `hulp.mjs:74-87` |
| `correctieRitBon` | `ritten/schermen.js:176` |
