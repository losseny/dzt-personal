# ZOE-08 De rem op zoekopdrachten per gebruiker

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem weigert een zoekopdracht als dezelfde gebruiker er in de laatste minuut al te veel deed.
- **Stand in v1:** aan.
- **Wie:** elke gebruiker heeft zijn eigen teller.
- **Schermen:** het zoekvenster van Command toont de tekst van de fout (`zoek/scherm.js:41`).
- **Routes, functie of taak:** `GET /api/zoek` (`zoek/zoek.mjs:219-221`).
- **Regels:**
  - De grens is `PER_MINUUT` = 60 zoekopdrachten binnen 60 seconden (`zoek/zoek.mjs:34`, `zoek/zoek.mjs:219-220`).
  - Boven de grens: status 429 met de tekst "Even rustig: te veel zoekopdrachten in een minuut. Probeer het zo opnieuw." (`zoek/zoek.mjs:220`).
  - De tijdstippen staan per gebruiker in een `Map` in het geheugen van het serverproces (`zoek/zoek.mjs:211`); er is geen tabel.
  - Een geweigerde zoekopdracht telt niet mee; een toegestane wel, ook als de zoekvraag leeg blijkt (`zoek/zoek.mjs:220-223`).
  - De controles op lengte en module komen voor de rem (`zoek/zoek.mjs:217-218`).
- **Gegevens:** geen.
- **Toets:** `zoek/toets.mjs` (regels 171-179).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `recent` (de teller) | `zoek/zoek.mjs:211` |
| De rem | `zoek/zoek.mjs:219-221` |
| `PER_MINUUT` | `zoek/zoek.mjs:34` |
