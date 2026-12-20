# DZT-portaal v2

> **Status:** bezig, fase 1 (in kaart brengen van v1)
> **Bijgewerkt tot:** 20 december 2026

**Stand:** 16 van de 55 modules zijn geschreven (heel Platform, heel Schil en Home, Uren, de team-MCP en ritten en reiskosten): 627
functionaliteiten in 843 bestanden. De overige 39 modules zijn niet geschreven; twee rondes met agents zijn op 20 december 2026 afgebroken door de
gebruikslimiet. De module `ritten-en-reiskosten` is als proef met het model Opus geschreven (de zestiende module). De uitkomst van de
mechanische controle staat in [controle/controle.md](controle/controle.md).

**Waarom dit bestand bestaat:** Losseny wil van het DZT-portaal een v2 maken en daarvoor eerst de code van v1 helemaal ontleden
(gezegd door Losseny, 20 december 2026: *"oke we gaan van dzt portaal een v2 maken. Ik wil de code helemaal ontleden en alle
functionaliteiten in kaart brengen in docs folder in dzt-portal-v2"*).

**Repo van v1:** `~/Projects/dzt-portal` (alleen lezen). Het dossier over v1 staat in [../dzt-portal/dzt-portal.md](../dzt-portal/dzt-portal.md).

**Begin bij:** [aanpak/aanpak.md](aanpak/aanpak.md). De modules: [modules/modules.md](modules/modules.md). De lijsten uit de code: [inventaris/inventaris.md](inventaris/inventaris.md).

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
| | 4b | De overige 54 modules: [modules/modules.md](modules/modules.md) | 14 geschreven, 40 niet gestart (20 december 2026) |
| | 5 | De doorsneden: inloggen en rechten, datamodel, koppelingen, achtergrondtaken, beveiliging, uitrol | niet gestart |
| | 6 | De controle: elke route, tabel en taak komt in een module terug: [controle/controle.md](controle/controle.md) | script klaar; draait mee bij elke ronde |
| | 7 | De index: één functionaliteitenlijst met verwijzingen | niet gestart |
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

Geen open vragen op 20 december 2026.

## Logboek

- **20 december 2026** (Losseny vroeg, Claude schreef): startbestand, het script `scripts/inventaris.py`, de inventaris, het sjabloon,
  het voorstel voor de indeling en de proefmodule Uren.
- **20 december 2026** (besluiten Losseny, Claude deed het): de map `docs` opgeheven, Uren verdeeld over een map met 46 bestanden voor
  de functionaliteiten en elf voor de onderwerpen, de inventaris verdeeld (routes per map), de indeling als script
  (`scripts/indeling.py`) met `mail/`, `kantoor/` en `werk/` over meer modules verdeeld.
- **20 december 2026** (Losseny: *"ga verder met een zo'n module af te maken met opus, zodat we kunnen kijken of upus het ook aan kan en we daardoor wat token kunnen sparen. niet gelijk verder gaan naar een ander module"*; Claude deed het): twee rondes met agents, 14 modules erbij; `scripts/controle.py`; proef met Opus op `ritten-en-reiskosten`.
- **20 december 2026** (gevonden door Claude): `adresteller.mjs` telt verzoeken per host voor de server (`adresteller.mjs:1-4`, `server.mjs:1769-1773`) en hoort niet bij ritten; in `scripts/indeling.py` verplaatst naar `platform/server`. De module `server` noemt het bestand alleen als verkeerd ingedeeld en beschrijft het nog niet als functionaliteit.
- **20 december 2026** (proef op verzoek van Losseny): `ritten-en-reiskosten` geschreven met het model Opus: 31 functionaliteiten in 43 bestanden, 421.563 tokens. Claude liep 13 vindplaatsen na in de code; ze klopten alle 13.
