# SCH-12 Groepen in het menu: in- en uitklappen en door naar de Home van de sectie

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de modules staan in groepen (Werk, Sales, Bedrijf, Communicatie, Team, Privé). Een groep klapt in en uit; de naam van de groep is een link naar de Home van die sectie.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** iedereen die het portaalmenu ziet.
- **Schermen:** het portaalmenu (SCH-11).
- **Routes, functie of taak:** geen route. In `teken` (`dzt-schil.js:896-916`).
- **Regels:** een groep is een `details`. Wie maar één module van een groep ziet, krijgt die module los zonder kopje (`dzt-schil.js:905`). De stand per groep staat in `localStorage` onder `dzt-menu` als JSON (`dzt-schil.js:899`, `dzt-schil.js:910`). Zonder eigen keuze begint een groep dicht (`dzt-schil.js:908`). Altijd open: de groep van de pagina waar je bent, de groep waar het eigen menu van de schil onder hangt en de groep van de Home per sectie die open staat (`dzt-schil.js:915`). Een klik op de naam gaat naar `/#sectie/<naam zonder accenten in kleine letters>` en laat de groep open (`dzt-schil.js:663`, `dzt-schil.js:909`, `dzt-schil.js:911`); een klik op de rest van de kop klapt in of uit en bewaart de stand (`dzt-schil.js:910`).
- **Gegevens:** geen tabel; `localStorage` `dzt-menu` per toestel en adres.
- **Toets:** `orders/toets.mjs:402` (de regel `inGroep(groep).length > 1` staat in de bron).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `inGroep`, de `details` per groep | `dzt-schil.js:895`, `dzt-schil.js:908` |
| `sectieSlug` | `dzt-schil.js:663` |
