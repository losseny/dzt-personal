# Roadmap: voorstel voor een regel in de CLAUDE.md van v1

> **Status:** voorstel (Claude, 21 december 2026); niet voorgelegd aan Dennie en niet in de repo van het portaal gezet
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [overgang.md](overgang.md), besluit 2.

**Waarom dit bestand bestaat:** Losseny wil dat de AI van Dennie bijhoudt wat er in v1 verandert, zodat het direct te zien en te ordenen
is voor v2. Dit is de tekst die daarvoor in de `CLAUDE.md` van `~/Projects/dzt-portal` zou kunnen komen. Claude past in die repo niets
aan.

## De tekst (voorstel)

```markdown
## Wijzigingen bijhouden voor v2

Er wordt aan een v2 van het portaal gewerkt. V1 is daarvoor per functionaliteit beschreven op commit `32aa05d1` (20 december 2026).
Alles wat daarna verandert, moet terug te vinden zijn.

Wie een wijziging samenvoegt in `module-1-uren`, schrijft in dezelfde commit één bestand:
`docs/wijzigingen-voor-v2/JJJJ-MM-DD-<onderwerp>.md`, met:

- **Wat verandert er voor de gebruiker**, in twee of drie zinnen, met voor wie (rol of recht).
- **Waarom** en wie het vroeg of besloot, met de datum.
- **Soort:** nieuw, gewijzigd, hersteld (een fout) of verwijderd.
- **Routes** die erbij kwamen, veranderden of weggingen (`METHODE /pad`).
- **Tabellen en kolommen** die erbij kwamen of veranderden, met het nummer van de migratie.
- **Achtergrondtaken, flags en rechten** die erbij kwamen of veranderden.
- **Bestanden** die zijn aangeraakt.
- **Wat het vervangt of uitzet** in wat er al was.

Geen bestand voor iets wat niemand merkt en niets aan routes, tabellen, taken, flags of rechten verandert (een toets, opruimwerk).
Geen klantnamen, geen geheimen en niets uit Strategie of privé.
```

## Waarom deze vorm

- **Eén bestand per wijziging** in een eigen map: geen lang bestand dat steeds groeit; elke notitie is te lezen zonder de rest.
- **In dezelfde commit:** dan is aan de commit te zien of de notitie er is.
- **De velden volgen de lijsten van de ontleding** (routes, tabellen, taken, flags, rechten), zodat een notitie direct bij een module
  en een functionaliteit is onder te brengen.
- **De volledigheid komt niet van deze regel** maar van git en de indeling ([overgang.md](overgang.md)); de notitie geeft de
  beschrijving en het waarom.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Is deze tekst goed om aan Dennie voor te leggen? | Losseny | |
| 2 | Komt de map in de repo van het portaal (`docs/wijzigingen-voor-v2/`) of ergens anders? | Losseny | |

## Logboek

- **21 december 2026** (Losseny noemde het idee; Claude schreef): eerste versie van de tekst.
