# Stap 1: voorbereiden en bespreken

Stap van de skill [code-ontleden](../SKILL.md). Volgende: [02-meetpunt.md](02-meetpunt.md).

**Wat je doet:** alleen kijken en de aanpak voorleggen. **Wat je bereikt:** Losseny heeft de keuzes gemaakt voordat er iets wordt geschreven.

## Eerst kijken (niets schrijven)

Kijk in de repo, zonder iets te wijzigen:

- **Waar staat de code** en is het één repo of meer? (Bij Neryx zijn er meer: zie `development/development.md`.) Bij meer repo's:
  per repo een eigen meetpunt en een eigen kopie; in een vindplaats staat dan de naam van de repo voor het pad.
- **Op welke branch en commit** staat de werkmap en zijn er niet-vastgelegde wijzigingen?
- **Omvang:** het aantal bestanden in git, per soort; het aantal regels code; het aantal mappen op het hoogste niveau; het aantal
  toetsbestanden. Tel, schat niet.
- **Welke documentatie is er al** (werkregels, architectuur, plannen)? Die is bron voor bedoeling en herkomst, geen bewijs.
- **Hoe is de code geschreven:** de taal, het raamwerk, waar een aanvraag binnenkomt, hoe een route, een opdracht, een tabel, een
  achtergrondtaak, een flag en een recht worden vastgelegd. Dit bepaalt de patronen van stap 3.

Voorbeeld van de telling (portaal, 20 december 2026): 1286 bestanden, 555 `.mjs`, 470 `.sql`, ruim 164.000 regels, 92 mappen.

## Voorleggen en vragen

Leg de stappen van de skill voor en stel deze vragen. Begin niet voor er antwoord is.

| # | Vraag | Wat bij het portaal is besloten (20 december 2026) |
|---|---|---|
| 1 | Welk meetpunt: welke branch of welke versie in productie? | De branch `module-1-uren` zoals hij die dag stond |
| 2 | Alleen beschrijven wat de code doet, of ook oordelen of ontwerpen? | Alleen beschrijven; knelpunten in een eigen bestand per module, zonder oplossing |
| 3 | Hoe diep: per functionaliteit, of tot op functie en bestand? | Per functionaliteit, met vindplaatsen. Het diepere onderzoek is later vervallen (21 december 2026) |
| 4 | Waar komt de documentatie te staan? | In dzt-personal, `development/<project>-v2/v1/`, niet in een map `docs` en niet in de repo van de code |
| 5 | Eerst één module als proef? | Ja; daarna pas de rest |

Voor Neryx geldt ook: de analyse voor de roadmap en de WBSO staat in `~/Projects/roadmap` (`CLAUDE.md` §1). Vraag waar de ontleding
van Neryx moet komen; neem de plek van het portaal niet zomaar over.

## Het hoofdbestand

Maak daarna de map en het hoofdbestand (`<map>.md`) met: Status, Stand, Waarom dit bestand bestaat (met het citaat), de repo, de
tabel Besluiten (datum, besluit, wie met citaat, bron), het Plan (fase, stap, wat, stand), Open (vragen aan Losseny) en het Logboek.
Voeg een regel toe aan `INDEX.md` en aan `development/development.md`.

## Klaar als

Losseny de vijf vragen heeft beantwoord en het hoofdbestand met zijn besluiten staat.
