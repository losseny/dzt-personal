# Feature: Beveiligingsmeldingen ophalen en naast de systemen van klanten leggen

> **Status:** gepland
> **Milestone:** [m16-team-en-leren](../m16-team-en-leren.md)
> **Module in v1:** [beveiliging](../../../../v1/modules/platform/beveiliging/beveiliging.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

De securitybot haalt openbare meldingen op bij Microsoft, CVE.org en CISA KEV en legt ze naast de documentatie van de systemen bij klanten. Per melding per klant komt er een treffer met een vervolgstap en een korte samenvatting. De beheerder zet de bot uit, in de schaduw of aan.

## Vervangt uit v1

- BEV-01 - Meldingen van Microsoft ophalen (MSRC)
- BEV-02 - Meldingen van CVE.org ophalen voor de eigen fabrikanten
- BEV-03 - Misbruik bijhouden uit CISA KEV
- BEV-04 - Meldingen matchen op de documentatie: treffers per klant
- BEV-05 - De vervolgstap bij een treffer
- BEV-11 - Samenvatting van een melding door het model
- BEV-18 - De schakelaars zetten op de server
- BEV-19 - De ronde van de bot en zijn drie standen

## Stand in v1

Ophalen staat aan achter beveiliging.bot. De bot begint in de stand schaduw; een treffer krijgt dan de stand schaduw. De samenvatting door het model kijkt niet naar de stand.

## Wat anders moet dan in v1

- Gaat mee zoals het is; in v2 is het een functie voor het team in het algemene portaal (afbakening).
- knelpunt 2: CVE-records boven de grens en mislukte records worden nooit meer opgehaald
- knelpunt 3: De KEV-lijst is leeg in de meeste rondes van MSRC en CVE
- knelpunt 4: Een lege cursor kan niet worden weggeschreven
- knelpunt 11: Namen en vaste gegevens in de code
- knelpunt 15: Weggezet is niet terug te zetten, twee vlaggen hebben geen opdracht
- knelpunt 16: De samenvatting loopt los van de stand en wordt niet vernieuwd
- knelpunt 17: Een fout in één stap stopt de rest van de ronde
- knelpunt 18: Elke ronde matcht alle meldingen van 60 dagen opnieuw

## Hangt af van

De documentatie per project (project-documenten); de weg naar het AI-model voor de samenvatting; terugkerende taken op de achtergrond.

## Open vragen

Geen.
