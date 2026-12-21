# Roadmap: de overgang van v1 naar v2

> **Status:** besloten op vier punten (Losseny, 21 december 2026); de regel voor v1 is een voorstel
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md). Dit is stap 2 van het plan van aanpak.

**Waarom dit bestand bestaat:** v1 draait in productie en verandert nog. Het plan moet zeggen hoe v2 v1 vervangt en hoe we bijhouden
wat er in v1 bij komt.

## Wat we weten

- V1 draait in productie en het team werkt er elke dag in.
- Dennie bouwt door aan v1. Op 20 december 2026 stond de repo een paar uur na het meetpunt al tien commits verder; de supportmail is
  na het meetpunt gebouwd ([mail van 19 december 2026](../../dzt-portal/mail/2026-12-19-supportmail-naar-portaal-linear-opzeggen-dennie.md)).
- V1 heeft één database met 349 tabellen. De regels over wie wat mag en wat geldig is, staan in de code van v1.

## De drie manieren die zijn afgewogen

| | Hoe | Voordeel | Nadeel |
|---|---|---|---|
| A. In één keer | v2 helemaal bouwen naast v1 en op één dag overstappen | v1 en v2 raken elkaar niet | Tot de overstap heeft niemand iets aan v2 en v1 verandert intussen |
| B. Per module, op de database van v1 | v2 neemt een module over en schrijft in dezelfde tabellen | Geen gegevens verhuizen | Twee systemen schrijven in dezelfde tabellen; v2 moet alle regels van v1 exact nadoen en kan het datamodel niet verbeteren zolang v1 leeft |
| C. Per module, met een eigen datamodel | v2 krijgt eigen tabellen; bij het overnemen van een module verhuizen de gegevens één keer en gaat die module in v1 uit | Schoon datamodel, per module winst, één systeem schrijft per module | Wat een module van een andere nodig heeft, moet v2 tijdelijk uit v1 lezen |

## Besluiten

| # | Besluit | Wat Losseny zei (21 december 2026) |
|---|---|---|
| 1 | Manier C: per module, met een eigen datamodel. | *"C"* |
| 2 | Wat v1 na het meetpunt verandert, wordt bijgehouden met een regel in de `CLAUDE.md` van het portaal, zo dat de AI van Dennie het meeste werk doet en wij direct zien wat er veranderd is en het kunnen ordenen. | *"Misschien beter om in de claude.md in dzt portal iets op te schrijve dat ergens wordt bijgehouden zodra hij iets maakt. Maar dan op zo'n manier dat de ai van dennie de meeste werk doet en wij dan het gelijk kunnen zien wat er veranderd is en gelijk organiseren??"* |
| 3 | Per feature wordt nagegaan wat er in v1 is veranderd. | *"per feature??"*; Claude: ja, als lichte controle bij de start van een feature; de hele inventaris per milestone |
| 4 | V1 blijft voor nu alleen lezen. Later nemen we v1 langzaam over, zodra de meeste kernmodules in v2 zitten. | *"voor nu alleen lezen. Later mischien beter om het dan langzaam over te nemen zodra de meeste van de core features erin zitten??"*; daarna: *"met kern bedoel ik meeste kern modulen"* |

## Hoe het bijhouden werkt (voorstel van Claude, 21 december 2026)

Twee bronnen naast elkaar:

| Bron | Wat hij geeft | Wie het doet |
|---|---|---|
| Git en de indeling | Welke bestanden sinds het meetpunt zijn gewijzigd en bij welke module ze horen. Volledig: het mist niets | Een script aan onze kant, met de indeling uit [../v1/scripts/indeling.py](../v1/scripts/indeling.py) |
| Een notitie per wijziging in v1 | Wat er voor de gebruiker veranderde, waarom en wie het besloot; welke routes, tabellen, taken en flags erbij kwamen | De AI van Dennie, op een regel in de `CLAUDE.md` van het portaal |

- De tekst van de regel staat als voorstel in [overgang-regel-voor-v1.md](overgang-regel-voor-v1.md). De `CLAUDE.md` van het portaal is
  het bestand met de werkregels van Dennie; of de regel erin komt is aan Losseny en Dennie. Claude past in die repo niets aan.
- V1 heeft al een regel voor een release note bij elke uitrol (`CLAUDE.md` van het portaal, "Release note bij elke uitrol"). Die note
  is in gewone taal voor het team, zonder techniek; de notitie hier is de technische tegenhanger.
- **Per feature:** bij de start kijken we wat er in v1 is veranderd aan de functionaliteiten die de feature vervangt.
  **Per milestone:** de hele inventaris opnieuw op een nieuw meetpunt.

## Wat dit niet oplost

- **Het doel schuift mee.** Alles wat in v1 bij komt, hoort bij "alles wat v1 kan" (eis 1). Bijhouden laat het zien, maar maakt het
  niet minder. Of een module in v1 bevriest zodra v2 hem overneemt, is niet besproken met Dennie.
- **De eerste periode zonder gebruikers.** Met besluit 4 gaat er pas iets over als de meeste kernmodules in v2 zitten. Welke modules
  de kern zijn, wordt bepaald in stap 3 (afbakening) en stap 6.
- **Inloggen tijdens de overgang:** iemand die in v1 is ingelogd moet zonder opnieuw inloggen in v2 kunnen. Dat hangt aan de keuze in
  [inloggen.md](inloggen.md), die is uitgesteld.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Komt de regel uit [overgang-regel-voor-v1.md](overgang-regel-voor-v1.md) in de `CLAUDE.md` van het portaal? Wie regelt dat met Dennie? | Losseny | |
| 2 | Bevriest een module in v1 zodra v2 hem overneemt? | Losseny, met Dennie | |
| 3 | Welke modules zijn de kernmodules die eerst in v2 moeten zitten? | Losseny | Volgt in stap 3 en stap 6 |

## Logboek

- **21 december 2026** (Losseny koos en antwoordde; Claude schreef): eerste versie.
- **21 december 2026** (Losseny: *"met kern bedoel ik meeste kern modulen"*; Claude schreef): besluit 4 en de open vraag aangepast van kernfeatures naar kernmodules.
