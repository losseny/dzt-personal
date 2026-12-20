# SCH-20 Inklapbaar menu op de computer

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop naast het merk klapt de zijbalk in tot een smalle balk met alleen iconen; de naam van elk item is dan de tooltip.
- **Stand in v1:** aan; geen flag; op elke pagina met `dzt-schil.js` behalve een pagina met `data-klant` op `<html>` (`dzt-schil.js:1397`). `[gecontroleerd]`.
- **Wie:** iedereen met een zijbalk met merkkop.
- **Schermen:** de zijbalk `.zij` met een `.lade-kop` (`dzt-schil.js:1414-1417`). De stijl geldt vanaf 1081 px breed (`dzt-app.css:180-183`).
- **Routes, functie of taak:** geen route. Het blok op `dzt-schil.js:1395-1428`.
- **Regels:** de stand staat in `localStorage` onder `dzt-zij` (`in` of `uit`); zonder keuze open (`dzt-schil.js:1398-1399`, `dzt-schil.js:1410`). Ingeklapt krijgt `<html>` de klasse `zij-in` en de variabele `--zij` de waarde `72px` (`dzt-schil.js:1401-1402`). De stand wordt synchroon bij het laden gezet (`dzt-schil.js:1405`). Een zijbalk zonder merkkop krijgt geen knop en blijft breed (`dzt-schil.js:1416`). Elk item zonder `title` krijgt zijn tekst als `title`; een item zonder icoon krijgt zijn eerste letter in `data-l` (`dzt-schil.js:1419-1423`).
- **Gegevens:** geen tabel; `localStorage` `dzt-zij` per toestel en adres.
- **Toets:** geen toets gevonden (gezocht op `zij-klap`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pas`, `knop`, `kijk` | `dzt-schil.js:1400`, `dzt-schil.js:1406`, `dzt-schil.js:1413` |
