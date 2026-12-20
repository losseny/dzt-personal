# DZT-portaal v2

> **Status:** bezig, fase 1 (in kaart brengen van v1)
> **Bijgewerkt tot:** 20 december 2026

**Stand:** de kale inventaris van v1 staat er, met een sjabloon voor de moduledocumenten en een voorstel voor de indeling in 50
documenten. De proefmodule Uren is geschreven (46 functionaliteiten) en wacht op de beoordeling van Losseny. De overige modules
zijn niet gestart.

**Waarom dit bestand bestaat:** Losseny wil van het DZT-portaal een v2 maken en daarvoor eerst de code van v1 helemaal ontleden
(gezegd door Losseny, 20 december 2026: *"oke we gaan van dzt portaal een v2 maken. Ik wil de code helemaal ontleden en alle
functionaliteiten in kaart brengen in docs folder in dzt-portal-v2"*).

**Repo van v1:** `~/Projects/dzt-portal` (alleen lezen). Het dossier over v1 staat in [../dzt-portal/dzt-portal.md](../dzt-portal/dzt-portal.md).

**Begin bij:** [docs/README.md](docs/README.md).

## Besluiten

| Datum | Besluit | Wie | Bron |
|---|---|---|---|
| 20 december 2026 | Het meetpunt is de branch `module-1-uren` zoals die op 20 december 2026 staat (commit `32aa05d1`) | Losseny (*"ja"* op de vraag of dat het meetpunt is) | deze sessie |
| 20 december 2026 | Alleen beschrijven wat v1 doet, zonder oordeel of ontwerp voor v2; knelpunten in een eigen rubriek per module, zonder oplossing | Losseny (*"akkoord"*) | deze sessie |
| 20 december 2026 | Diepte: per functionaliteit; dit is de basis voor later onderzoek tot op functie en bestand | Losseny (*"per functionaliteit, maar het doel is om dat als basis te gebruiken om dan onderzoek te doen tot op functie en bestand"*) | deze sessie |
| 20 december 2026 | De documentatie staat in dzt-personal, in development, in een eigen v2-map | Losseny (*"nee zet het in dzt personal in development in een v2 map"*) | deze sessie |
| 20 december 2026 | Eerst één module als proef, daarna pas de rest parallel | Losseny (nam het advies van Claude over) | deze sessie |

De map heet `development/dzt-portal-v2/`. Die naam koos Claude als lezing van "een v2 map" `[niet bevestigd]`.

## Plan

| Fase | Stap | Wat | Stand |
|---|---|---|---|
| 1. In kaart brengen | 1 | Het meetpunt vastzetten | klaar (20 december 2026) |
| | 2 | De kale inventaris uit de code: [docs/inventaris/](docs/inventaris/) | klaar (20 december 2026) |
| | 3a | Het sjabloon voor een moduledocument: [docs/sjabloon-module.md](docs/sjabloon-module.md) | bijgesteld na de proef (20 december 2026); wacht op Losseny |
| | 3b | De indeling van mappen en bestanden in moduledocumenten: [docs/indeling.md](docs/indeling.md) | voorstel Claude, niet besloten |
| | 3c | De proefmodule Uren: [docs/modules/uren.md](docs/modules/uren.md) | geschreven, wacht op beoordeling door Losseny |
| | 3d | De overige moduledocumenten, parallel | niet gestart (wacht op 3c) |
| | 4 | De doorsneden: inloggen en rechten, datamodel, koppelingen, achtergrondtaken, beveiliging, uitrol | niet gestart |
| | 5 | De controle: elke route, tabel en elk bestand komt in een document terug; de rest op een lijst "niet toegewezen" | niet gestart |
| | 6 | De index: één functionaliteitenlijst met verwijzingen | niet gestart |
| 2. Verdiepen | | Onderzoek tot op functie en bestand, met de moduledocumenten als ingang | niet gestart |

## Wat de proef opleverde

Gevonden door Claude op 20 december 2026, in [docs/modules/uren.md](docs/modules/uren.md):

- 46 functionaliteiten (`URN-01` tot en met `URN-46`), 12 verschillen tussen documentatie en code (sectie 13) en 18 knelpunten
  zonder oplossing (sectie 14).
- Claude liep 13 vindplaatsen uit het document zelf na in de code; ze klopten alle 13. De rest is niet door een tweede lezer
  nagelopen.
- De kernroutes van Uren staan in `server.mjs` en niet in de bestanden van de module. Dat geldt waarschijnlijk voor meer modules
  en staat nu als regel 9 in het sjabloon.
- Het document is geschreven met de eerste versie van het sjabloon. De velden Stand in v1 en Schermen zijn er nog niet in verwerkt.
- De toetsen zijn alleen op de koppen van de blokken gelezen, niet per bewering.
- De proef vond een fout in het inventarisscript (flags in een `INSERT` met meerdere rijen werden gemist). Hersteld: 138 flags
  in plaats van 136.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Is het moduledocument van Uren zoals je het wilt (diepte, opbouw, lengte)? Wat moet anders in het sjabloon? | Losseny | |
| 2 | Klopt de indeling in 12 domeinen en 50 documenten, met de twijfelgevallen onderaan [docs/indeling.md](docs/indeling.md)? | Losseny | |
| 3 | Mag de rest parallel met meerdere agents? Dat kost veel meer tokens dan één voor één. | Losseny | |
| 4 | Klopt de naam `development/dzt-portal-v2/`? | Losseny | |

## Logboek

- **20 december 2026** (Losseny vroeg, Claude schreef): startbestand, het script `scripts/inventaris.py`, de inventaris, het sjabloon,
  het voorstel voor de indeling en de proefmodule Uren.
