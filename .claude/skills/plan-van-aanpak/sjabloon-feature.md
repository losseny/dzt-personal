# Sjabloon: een feature

Sjabloon van de skill [plan-van-aanpak](SKILL.md). Kopieer het naar `roadmap/milestones/sjabloon-feature.md` van het project.

Een feature staat onder een milestone, in de map van de module van v1 waar hij uit komt:
`milestones/<milestone>/<module>/<korte-naam>.md`. Een feature is een stuk dat een gebruiker of beheerder kan gebruiken. Hij noemt de
functionaliteiten van de oude versie die hij vervangt, als code met titel (bij het portaal: `URN-02 - Een uur schrijven`). Het statusblok
bovenaan volgt de opbouw van Logidon.

## Regels

1. **Elke functionaliteit van v1 staat bij precies één feature.** `scripts/milestones.py` controleert dat op de regels onder
   "Vervangt uit v1". Schrijf die regels daarom exact als `- CODE-NN - titel`, met de titel uit de ontleding.
2. **Een feature is niet te groot en niet te klein:** wat een gebruiker als één ding herkent. De groepen waarin de ontleding de
   functionaliteiten van een module zet, zijn het begin; splits een groep als er duidelijk verschillende dingen in zitten.
3. **Geen oplossingen en geen ontwerp.** Onder "Wat anders moet dan in v1" staan de knelpunten van de oude versie die de feature raken, met het
   nummer en de titel uit `knelpunten.md` van de module en wat de afbakening over de module besloot. Niet hoe v2 het oplost.
4. **Geen schattingen:** geen uren, dagen of data.
5. **Niet overnemen:** namen van klanten, persoonsgegevens, e-mailadressen, geheimen en de inhoud van privé-onderdelen.
6. **Taal:** Nederlands, kort en feitelijk, geen emoji's, geen komma voor "en".
7. **Tasks staan hier niet.** Die komen in het gekozen takensysteem (bij het portaal: GitHub Projects) als het werk aan de feature begint.

## De vorm

```markdown
# Feature: <titel, vanuit de gebruiker>

> **Status:** gepland
> **Milestone:** <link naar het hoofdbestand van de milestone>
> **Module in v1:** <link naar het hoofdbestand van de module in v1>
> **Portaal:** algemeen | Mijn DZT | ontwikkeling | de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `<8 tekens>` (<datum>)
> **Bronnen:** <links naar de afbakening van het domein en, als het geldt, naar een eis of een besluit>

## Wat de gebruiker kan

Twee tot vier zinnen: wat een gebruiker of beheerder met deze feature kan en wie (rol).

## Vervangt uit v1

- CODE-01 - titel van de functionaliteit
- CODE-02 - titel van de functionaliteit

## Stand in v1

Eén of twee zinnen: wat hiervan in v1 aan staat, achter een flag staat, in de schaduw draait of is doorgestuurd, volgens de ontleding.

## Wat anders moet dan in v1

- Wat de afbakening over de module besloot (bijvoorbeeld: twee schermen worden er één).
- De knelpunten van de oude versie die deze feature raken: `knelpunt <nr>: <titel>`. Geen oplossing erbij.

## Hangt af van

Andere features of modules die er eerst moeten zijn, voor zover dat uit de ontleding blijkt (`koppelingen.md` van de module).

## Open vragen

Wat voor deze feature nog besloten moet worden, of "Geen".
```

## Een feature zonder module van v1

Nieuw werk (bijvoorbeeld de overname van de oude versie) staat in
`milestones/<milestone>/nieuw/<korte-naam>.md`, zonder de sectie "Vervangt uit v1" en met "Module in v1: geen, nieuw werk".
