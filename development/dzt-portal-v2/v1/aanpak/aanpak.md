# Aanpak: v1 van het DZT-portaal ontleden

**Meetpunt:** repo `dzt-portal`, branch `module-1-uren`, commit `32aa05d1be32374df3f91e1d0c1ff2d22f69107c`
(20 december 2026, 10:19). Alles in `development/dzt-portal-v2/v1/` beschrijft de code op die commit.

**Wat dit is:** een beschrijving van wat v1 van het portaal doet, per functionaliteit, als basis voor v2. Het is geen ontwerp voor
v2 en geen oordeel over v1. Knelpunten staan per module in een eigen bestand, zonder oplossing.

**Waarvoor het dient:** alle functionaliteiten van v1 in kaart, als basis voor het plan van aanpak voor v2
([../../roadmap/roadmap.md](../../roadmap/roadmap.md)). Het onderzoek tot op functie en bestand dat daarna zou volgen is vervallen (besluit
Losseny, 21 december 2026); elk bestand van een functionaliteit sluit nog wel af met de ingangen die daarvoor bedoeld waren.

## Waar staat wat

| Ik zoek | Ga naar |
|---|---|
| Het plan, de besluiten en waar we staan | [../v1.md](../v1.md) |
| De modules, per domein | [../modules/modules.md](../modules/modules.md) |
| Alle functionaliteiten op een rij | [../index/index.md](../index/index.md) |
| De uitkomst van de controles | [../controle/controle.md](../controle/controle.md) |
| De kale lijsten uit de code | [../inventaris/inventaris.md](../inventaris/inventaris.md) |
| Hoe een module is opgebouwd en welke regels gelden | [sjabloon-module.md](sjabloon-module.md) |
| Welke map en welk bestand van de repo bij welke module hoort | [indeling.md](indeling.md) |
| De scripts | `../scripts/` |

## De stappen

| Stap | Wat je doet | Wat je bereikt |
|---|---|---|
| 1 | Het meetpunt vastzetten: één commit | Elke bewering is na te rekenen op dezelfde code |
| 2 | De inventaris maken met `scripts/inventaris.py` | Kale lijsten van routes, tabellen, taken, flags, rechten, schermen, tools en toetsen; later de controle op volledigheid |
| 3 | De indeling maken met `scripts/indeling.py` | Elk bestand van de repo hoort bij precies één module |
| 4 | Per module de map schrijven volgens het sjabloon | Alle functionaliteiten, elk in een eigen bestand met vindplaatsen |
| 5 | De doorsneden schrijven (inloggen en rechten, datamodel, koppelingen, achtergrondtaken, beveiliging, uitrol) | Wat over modules heen loopt staat op één plek |
| 6 | De controle: elke route, tabel en taak uit de inventaris komt in een module terug | Een lijst van wat niet is beschreven |
| 7 | De index: één functionaliteitenlijst | Eén ingang op alle functionaliteiten |

## Opnieuw maken

De repo van het portaal gaat door na het meetpunt. Maak daarom een eigen kopie op het meetpunt en laat de werkmap van het portaal
met rust:

```bash
git clone --no-checkout ~/Projects/dzt-portal /tmp/dzt-portal-32aa05d1
git -C /tmp/dzt-portal-32aa05d1 checkout --detach 32aa05d1be32374df3f91e1d0c1ff2d22f69107c
```

Daarna, vanuit de hoofdmap van dzt-personal:

```bash
python3 -I development/dzt-portal-v2/v1/scripts/inventaris.py /tmp/dzt-portal-32aa05d1 32aa05d1
python3 -I development/dzt-portal-v2/v1/scripts/indeling.py /tmp/dzt-portal-32aa05d1
python3 -I development/dzt-portal-v2/v1/scripts/controle.py /tmp/dzt-portal-32aa05d1
python3 -I development/dzt-portal-v2/v1/scripts/index.py
```

De scripts lezen alleen in de repo van het portaal. Het derde controleert de modules en het vierde maakt de index. Het eerste weigert op een andere commit of met gewijzigde bestanden. Het
tweede meldt elk bestand dat niet of dubbel is toegewezen en werkt de lijst van modules bij.

## Bekende verschillen en grenzen

- De architectuur van v1 noemt "ongeveer 480" routes (`docs/ARCHITECTURE.md`, regel 66, stand 15 december 2026); de telling op het
  meetpunt geeft 751. Het verschil is niet uitgezocht `[onbekend]`.
- De stand in productie staat hier niet: welke flags aan staan, welke rechten een rol nu heeft en wat er in de database staat
  `[onbekend]`.
- Geheimen, namen van klanten, persoonlijke gegevens van medewerkers en de inhoud van Strategie, HR en de privé-onderdelen van de
  eigenaar staan hier niet. Daarvan staat hier alleen wat het scherm kan en wie erbij mag.
- Op 20 december 2026 stond de werkmap van het portaal al tien commits voorbij het meetpunt. Wat daarin is veranderd, is niet
  beschreven.
