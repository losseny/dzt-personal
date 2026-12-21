# PUI-42 Klant en project koppelen aan een SLC

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke gelezen licentie zoekt het portaal de klant en het project: eerst op de exacte SLC in het portaal, anders op de naam van de licentiehouder; anders blijft het een vraag.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** de kolom Koppeling in het overzicht: Op SLC, Op naam, Met de hand of Welke klant? met de kandidaten (`sales/sales.js:131-132`).
- **Routes, functie of taak:** `koppel` (`licentie/licentie.mjs:123-135`), `waarStaatSlc` (`licentie/licentie.mjs:114-120`), `klantOpNaam` (`licentie/licentie.mjs:67-72`).
- **Regels:**
  - SLC: de hele SLC in een projecttaak (tekst of omschrijving), in een offerte (titel of regels) of in de documentatie (serie, notitie of naam) (`licentie/licentie.mjs:114-119`).
  - Eén klant: die klant; het project als er één project is of één lopend project (`licentie/licentie.mjs:126-129`). Meer klanten: een vraag met de kandidaten (`licentie/licentie.mjs:131`).
  - Naam: alle woorden van de klantnaam in de naam van de licentiehouder, of het eerste woord als geen andere klant zo begint; alleen actieve, niet samengevoegde, niet-demo klanten; precies één treffer is koppeling `naam` zonder project (`licentie/licentie.mjs:66-72`, `licentie/licentie.mjs:132-133`).
  - Anders `vraag` met hooguit 10 kandidaten (`licentie/licentie.mjs:134`).
- **Gegevens:** leest `projectstap`, `offerte`, `projectdoc`, `project`, `klant`.
- **Toets:** koppeling `slc` met klant en project (`licentie/toets.mjs:129-131`); de quote op naam (`licentie/toets.mjs:153`).
- **Zekerheid:** `[gecontroleerd]`; `naamWoorden` (`werk/projectauto.mjs`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppel`, `waarStaatSlc`, `klantOpNaam` | `licentie/licentie.mjs:123`, `licentie/licentie.mjs:114`, `licentie/licentie.mjs:67` |
