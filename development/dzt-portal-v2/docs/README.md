# DZT-portaal v1 ontleed: alle functionaliteiten

**Meetpunt:** `~/Projects/dzt-portal`, branch `module-1-uren`, commit `32aa05d1be32374df3f91e1d0c1ff2d22f69107c`
(20 december 2026, 10:19). Alles in deze map beschrijft de code op die commit.

**Wat dit is:** een beschrijving van wat v1 van het portaal doet, per functionaliteit, als basis voor v2. Het is geen ontwerp voor
v2 en geen oordeel over v1. Knelpunten staan per module in een eigen sectie, zonder oplossing.

**Waarvoor het dient:** eerst alle functionaliteiten in kaart, daarna onderzoek tot op functie en bestand. Elk moduledocument sluit
daarom af met de ingangen voor dat vervolgonderzoek.

## Waar staat wat

| Ik zoek | Ga naar |
|---|---|
| Het plan en waar we staan | [../dzt-portal-v2.md](../dzt-portal-v2.md) |
| Hoe een moduledocument is opgebouwd en welke regels gelden | [sjabloon-module.md](sjabloon-module.md) |
| Welke map en welk bestand in welk document komt | [indeling.md](indeling.md) (voorstel) |
| De kale lijsten uit de code | [inventaris/](inventaris/) |
| De moduledocumenten | `modules/` |

## De inventaris

Gemaakt met [../scripts/inventaris.py](../scripts/inventaris.py): alleen tellen en zoeken op vaste patronen. Elk bestand noemt
bovenaan zijn patroon en wat het daardoor kan missen.

| Lijst | Wat | Aantal op het meetpunt |
|---|---|---|
| [01-modules.md](inventaris/01-modules.md) | mappen en losse bestanden, met regels, routes, tabellen, taken, flags en toetsen per map | 92 mappen, 109 losse bestanden, 1286 bestanden |
| [02-routes.md](inventaris/02-routes.md) | elke route met bestand en regel | 751 |
| [03-tabellen.md](inventaris/03-tabellen.md) | elke tabel, de migratie die hem maakt en de bestanden die hem gebruiken | 349 |
| [04-achtergrondtaken.md](inventaris/04-achtergrondtaken.md) | elke taak met soort (regel of AI), interval en plek | 97 aanroepen, 93 namen |
| [05-vlaggen.md](inventaris/05-vlaggen.md) | feature flags uit de migraties en de code | 138 |
| [06-rechten.md](inventaris/06-rechten.md) | permissies per rol uit de migraties | 39 |
| [07-schermen.md](inventaris/07-schermen.md) | pagina's, paden, service workers | 26 pagina's, 79 paden |
| [08-mcp-tools.md](inventaris/08-mcp-tools.md) | de tools van de koppeling met Claude | 109 |
| [09-extern.md](inventaris/09-extern.md) | externe adressen in de code | 46 hosts |
| [10-toetsen.md](inventaris/10-toetsen.md) | toetsbestanden en of ze in de keten staan | 148 |

De architectuur van v1 noemt "ongeveer 480" routes (`docs/ARCHITECTURE.md`, regel 66, stand 15 december 2026); de telling op het
meetpunt geeft 751. Het verschil is niet uitgezocht `[onbekend]`: het kan aan het patroon liggen of aan de groei sinds die tekst.

## Opnieuw maken

Vanuit de hoofdmap van dzt-personal, met de repo van het portaal op het meetpunt en zonder gewijzigde bestanden:

```bash
python3 -I development/dzt-portal-v2/scripts/inventaris.py ~/Projects/dzt-portal 32aa05d1
```

Het script leest alleen en weigert op een andere commit. Voor een nieuw meetpunt: geef de nieuwe commit mee en pas het meetpunt in
dit bestand en in de moduledocumenten aan.

## Wat hier niet in staat

- De stand in productie: welke flags aan staan, welke rechten een rol nu heeft, wat er in de database staat `[onbekend]`.
- Geheimen, namen van klanten, persoonlijke gegevens van medewerkers en de inhoud van Strategie, HR en de privé-onderdelen van de
  eigenaar. Daarvan staat hier alleen wat het scherm kan en wie erbij mag.
