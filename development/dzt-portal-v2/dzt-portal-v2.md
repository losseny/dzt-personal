# DZT-portaal v2

> **Status:** fase 1 (in kaart brengen van v1) geschreven; wacht op de beoordeling van Losseny
> **Bijgewerkt tot:** 21 december 2026

**Stand:** alle 55 modules van v1 zijn geschreven: 1980 functionaliteiten, verdeeld over 12 domeinen. De
mechanische controle vindt alle 749 routes, alle 349 tabellen en alle 86 achtergrondtaken in een module terug en alle 67.390
vindplaatsen wijzen naar een bestaande regel
([controle/controle.md](controle/controle.md)). Niet gedaan: een tweede lezer die de beweringen zelf naloopt (alleen steekproeven bij
Uren en bij ritten en reiskosten), en een besluit over de 157 meldingen van schrijvers over de indeling.

**Waarom dit bestand bestaat:** Losseny wil van het DZT-portaal een v2 maken en daarvoor eerst de code van v1 helemaal ontleden
(gezegd door Losseny, 20 december 2026: *"oke we gaan van dzt portaal een v2 maken. Ik wil de code helemaal ontleden en alle
functionaliteiten in kaart brengen in docs folder in dzt-portal-v2"*).

**Repo van v1:** `~/Projects/dzt-portal` (alleen lezen). Het dossier over v1 staat in [../dzt-portal/dzt-portal.md](../dzt-portal/dzt-portal.md).

**Begin bij:** [aanpak/aanpak.md](aanpak/aanpak.md). De modules: [modules/modules.md](modules/modules.md). Alle functionaliteiten op een rij: [index/index.md](index/index.md). De lijsten uit de code: [inventaris/inventaris.md](inventaris/inventaris.md).

## Besluiten

| Datum | Besluit | Wie | Bron |
|---|---|---|---|
| 20 december 2026 | Het meetpunt is de branch `module-1-uren` zoals die op 20 december 2026 staat (commit `32aa05d1`) | Losseny (*"ja"* op de vraag of dat het meetpunt is) | deze sessie |
| 20 december 2026 | Alleen beschrijven wat v1 doet, zonder oordeel of ontwerp voor v2; knelpunten in een eigen rubriek per module, zonder oplossing | Losseny (*"akkoord"*) | deze sessie |
| 20 december 2026 | Diepte: per functionaliteit; dit is de basis voor later onderzoek tot op functie en bestand | Losseny (*"per functionaliteit, maar het doel is om dat als basis te gebruiken om dan onderzoek te doen tot op functie en bestand"*) | deze sessie |
| 20 december 2026 | De documentatie staat in dzt-personal, in development, in een eigen v2-map | Losseny (*"nee zet het in dzt personal in development in een v2 map"*) | deze sessie |
| 20 december 2026 | Eerst één module als proef, daarna pas de rest parallel | Losseny (nam het advies van Claude over) | deze sessie |

| 20 december 2026 | De proef met Uren is goed | Losseny (*"ja de proef is goed"*) | deze sessie |
| 20 december 2026 | Niet in een map `docs`: alles direct in `dzt-portal-v2` | Losseny (*"je hoeft het niet in de docs folder te stoppen. Zet het in dzt-portal-v2"*) | deze sessie |
| 20 december 2026 | De indeling is goed. Geen megabestanden: alles zo veel mogelijk verdeeld, goed georganiseerd in mappen | Losseny (*"ja is goed. mega bestanden zijn niet de bedoeling alles zo veel mogelijk verdeeld, zodat het makkelijk te zien welke bestand welk onderwerp bespreekt en alles moet goed georganiseerd zijn in folders en die folders moeten goed georganiseerd worden"*) | deze sessie; ook als regel in `CLAUDE.md` §2 |
| 20 december 2026 | De rest mag parallel met meerdere agents | Losseny (*"ja"*) | deze sessie |
| 20 december 2026 | De naam `development/dzt-portal-v2/` klopt | Losseny (*"klopt"*) | deze sessie |

## Plan

| Fase | Stap | Wat | Stand |
|---|---|---|---|
| 1. In kaart brengen | 1 | Het meetpunt vastzetten | klaar (20 december 2026) |
| | 2 | De inventaris uit de code: [inventaris/inventaris.md](inventaris/inventaris.md) | klaar (20 december 2026) |
| | 3 | Het sjabloon ([aanpak/sjabloon-module.md](aanpak/sjabloon-module.md)) en de indeling ([aanpak/indeling.md](aanpak/indeling.md)) | besloten (20 december 2026) |
| | 4a | De proefmodule Uren: [modules/uren-en-reizen/uren/uren.md](modules/uren-en-reizen/uren/uren.md) | goedgekeurd door Losseny (20 december 2026) |
| | 4b | De overige 54 modules: [modules/modules.md](modules/modules.md) | geschreven (21 december 2026): 15 met het model Fable, 39 met Opus |
| | 5 | De doorsneden: inloggen en rechten, datamodel, koppelingen, achtergrondtaken, beveiliging, uitrol | ondergebracht als modules in [modules/platform/](modules/platform/platform.md); geen aparte documenten |
| | 6 | De controle: elke route, tabel en taak komt in een module terug: [controle/controle.md](controle/controle.md) | gedraaid (21 december 2026) |
| | 7 | De index: één functionaliteitenlijst met verwijzingen: [index/index.md](index/index.md) | klaar (21 december 2026) |
| 2. Verdiepen | | Onderzoek tot op functie en bestand, met de modules als ingang | niet gestart |

## Wat de proef opleverde

Gevonden door Claude op 20 december 2026, in [modules/uren-en-reizen/uren/](modules/uren-en-reizen/uren/uren.md):

- 46 functionaliteiten (`URN-01` tot en met `URN-46`), 12 verschillen tussen documentatie en code en 18 knelpunten zonder oplossing.
- Claude liep 13 vindplaatsen zelf na in de code; ze klopten alle 13. De rest is niet door een tweede lezer nagelopen.
- De kernroutes van Uren staan in `server.mjs` en niet in de bestanden van de module. Dat staat nu als regel 10 in het sjabloon.
- De toetsen zijn alleen op de koppen van de blokken gelezen, niet per bewering.
- De proef vond een fout in het inventarisscript (flags in een `INSERT` met meerdere rijen werden gemist). Hersteld: 138 flags.
- De werkmap van het portaal stond later op de dag tien commits voorbij het meetpunt. Er wordt daarom gelezen uit een eigen kopie
  op het meetpunt ([aanpak/aanpak.md](aanpak/aanpak.md)).

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | De schrijvers meldden 157 keer dat een bestand volgens hen bij een andere module hoort ([controle/verkeerd-ingedeeld.md](controle/verkeerd-ingedeeld.md)). Welke nemen we over in de indeling? | Losseny | Nagelopen op 21 december 2026 met een voorstel per soort en zes vragen: [controle/indeling-nagelopen/indeling-nagelopen.md](controle/indeling-nagelopen/indeling-nagelopen.md). Vraag 1 en 2 besloten en doorgevoerd op 21 december 2026 ([controle/indeling-nagelopen/doorgevoerd.md](controle/indeling-nagelopen/doorgevoerd.md)); vraag 3 tot en met 6 nog niet besloten |
| 2 | ~~110 vindplaatsen wijzen niet naar een bestaande regel. Herstellen per module?~~ | Losseny | Hersteld op 21 december 2026 (Losseny: *"herstel de 110 vindplaatsen die niet kloppen"*); zie het logboek |
| 3 | Moet een tweede lezer de beweringen per module nalopen voordat fase 2 begint, en zo ja bij welke modules eerst? | Losseny | |
| 4 | De lijsten in `index/` per domein zijn 150 tot 400 regels. Verder verdelen per module? | Losseny | |
| 5 | Pushen naar GitHub is door de automatische modus geblokkeerd (20 december 2026); het werk staat alleen lokaal op de branch `worktree-dzt-portal-v2-docs`. Pushen en samenvoegen in `main`? | Losseny | |

## Logboek

- **20 december 2026** (Losseny vroeg, Claude schreef): startbestand, het script `scripts/inventaris.py`, de inventaris, het sjabloon,
  het voorstel voor de indeling en de proefmodule Uren.
- **20 december 2026** (besluiten Losseny, Claude deed het): de map `docs` opgeheven, Uren verdeeld over een map met 46 bestanden voor
  de functionaliteiten en elf voor de onderwerpen, de inventaris verdeeld (routes per map), de indeling als script
  (`scripts/indeling.py`) met `mail/`, `kantoor/` en `werk/` over meer modules verdeeld.
- **20 december 2026** (Losseny: *"ga verder met een zo'n module af te maken met opus, zodat we kunnen kijken of upus het ook aan kan en we daardoor wat token kunnen sparen. niet gelijk verder gaan naar een ander module"*; Claude deed het): twee rondes met agents, 14 modules erbij; `scripts/controle.py`; proef met Opus op `ritten-en-reiskosten`.
- **20 december 2026** (gevonden door Claude): `adresteller.mjs` telt verzoeken per host voor de server (`adresteller.mjs:1-4`, `server.mjs:1769-1773`) en hoort niet bij ritten; in `scripts/indeling.py` verplaatst naar `platform/server`. De module `server` noemt het bestand alleen als verkeerd ingedeeld en beschrijft het nog niet als functionaliteit.
- **20 december 2026** (proef op verzoek van Losseny): `ritten-en-reiskosten` geschreven met het model Opus: 31 functionaliteiten in 43 bestanden, 421.563 tokens. Claude liep 13 vindplaatsen na in de code; ze klopten alle 13.
- **20 en 21 december 2026** (Losseny: *"ja ga verder met opus doe steeds 2 tegelijk"* en *"blijf door gaan steeds 2 tegelijk tot je bij de laatste module bent"*; Claude deed het): de overige 39 modules geschreven met Opus, twee tegelijk. Eén ronde van 13 agents schreef niets omdat de agents een statusvraag van Losseny als hun opdracht lazen; daarna opnieuw gestart.
- **21 december 2026** (Claude): `scripts/index.py` en [index/](index/index.md); de controle over alle 55 modules; de meldingen van de schrijvers over de indeling verzameld in `controle/verkeerd-ingedeeld.md`.
- **21 december 2026** (Losseny: *"herstel de 110 vindplaatsen die niet kloppen"*; Claude deed het): geen van de 110 was een verkeerde verwijzing naar code. 96 waren een migratie zonder map ervoor, waarvan de naam niet uniek is omdat `migraties/terug/` een bestand met dezelfde naam heeft; 14 verwezen naar een bestand van deze documentatie (`inventaris/`, `aanpak/`). Hersteld met een script: alle 785 vindplaatsen van een migratie zonder map hebben nu `migraties/` ervoor (ook de 689 die de controle al wel kon herleiden) en 19 verwijzingen naar de eigen documentatie zijn een link met de regel erachter. Bij elk is eerst gecontroleerd dat het bestand en de regel bestaan. De controle geeft nu 67.390 goed en 0 niet gevonden. Of de bewering bij een vindplaats klopt, is hiermee niet nagelopen.
- **21 december 2026** (Losseny: *"loop de 157 meldingen over de indeling na"*; Claude deed het): de meldingen ingedeeld in vijf soorten en nagelopen met `scripts/gebruik.py`; voorstellen in `controle/indeling-nagelopen/`. Aan de indeling en de modules is niets veranderd.
- **21 december 2026** (besluit Losseny, 21 december 2026: *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*; Claude deed het): 55 bestanden verplaatst in de indeling (43 scripts en 12 andere bestanden). De beschrijvingen zijn niet herschreven; 12 verplaatste bestanden worden in hun nieuwe module nog niet genoemd.
- **21 december 2026** (Losseny: *"beschrijf de 12 bestanden in hun nieuwe module"*; Claude liet het doen door negen schrijvers met Opus): de 12 verplaatste bestanden zijn beschreven in hun nieuwe module (13 nieuwe functionaliteiten, 1980 in totaal). De oude beschrijving van `mail/cc-dagzin.js` (MLK-54) bleek niet te kloppen met de code; zie `controle/indeling-nagelopen/doorgevoerd.md`.
