# Bedrijf: open vragen en niet onderzocht

**Module:** [Bedrijf](bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor Dennie of Losseny

1. Is de import in productie gedraaid? Wanneer voor het laatst en op welk systeem (zie [knelpunten](knelpunten.md) punt 1)?
2. Zijn de onderwerpen in `LEEG` (`bedrijf/bedrijf.mjs:19`) inmiddels ergens vastgelegd?
3. Zijn de verhuisdatum en het trainingspartnerschap bevestigd? De code zet bij beide "nog bevestigen" (`bedrijf/bedrijf.mjs:37`, `bedrijf/bedrijf.mjs:47`).
4. Is het de bedoeling dat het overzicht ook in Command werkt, of alleen op het portaal (`bedrijf/bedrijf.mjs:6` tegenover `bedrijf/toets.mjs:82-84`)?

## Buiten de code

5. Hoeveel rijen `bedrijf_gegeven` in productie heeft en of de vijf archief-id's daar bestaan.
6. Wat er in de instelling `bedrijf` in productie staat.

## Niet onderzocht

7. `notion-archief/archiveer.mjs`: hoe de tekst van een archiefpagina wordt gemaakt, waar het uitlezen van afhangt.
8. Wat `/sales` in Command toont aan iemand die geen eigenaar is.
9. Of het scherm van de sectie Bedrijf en de kaartenlijst in `portaal/portaal.js` tegels of kaarten verbergen voor wie geen toegang heeft.
10. `isFitEigenaar` en het verschil met de controle in de route.
