# PUI-47 Licenties en Care Plus op de projectpagina

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de projectpagina toont de actuele licenties van het project, of van de klant als de licentie geen project heeft, met Care Plus tot en een kleur.
- **Stand in v1:** aan; de kaart staat er als er licenties zijn of het project van soort `upgrade` is, niet voor een partner (`werk/scherm.js:2225`). `[gecontroleerd]`.
- **Wie:** wie de projectpagina mag lezen (module Projecten).
- **Schermen:** kaart Licenties en Care Plus (`licentieKaart`, `werk/scherm.js:4419-4430`). Care Basic zonder einddatum heet permanent (`werk/scherm.js:4425-4426`).
- **Routes, functie of taak:** `licentiesVan` (`licentie/licentie.mjs:262-268`) en `careKleur` (`licentie/licentie.mjs:105-109`), aangeroepen in de route van de projectpagina (`werk/projecten.mjs:443`).
- **Regels:** alleen actuele rijen van het project of van de klant zonder project, op einddatum (`licentie/licentie.mjs:265-267`).
- **Gegevens:** leest `licentie`.
- **Toets:** `licentie/toets.mjs:237`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `licentiesVan`, `licentieKaart` | `licentie/licentie.mjs:262`, `werk/scherm.js:4421` |
