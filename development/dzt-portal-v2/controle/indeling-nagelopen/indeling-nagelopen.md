# Indeling nagelopen: de 157 meldingen van de schrijvers

> **Status:** voorstel (Claude, 21 december 2026), nog niet besloten door Losseny.

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Stand:** alle 157 meldingen uit [../verkeerd-ingedeeld.md](../verkeerd-ingedeeld.md) zijn ingedeeld in vijf soorten en per soort nagelopen. Er is niets aan de indeling of aan de modules veranderd: een voorstel van Claude is geen besluit.

**Waarom dit bestand bestaat:** gevraagd door Losseny op 21 december 2026 (*"loop de 157 meldingen over de indeling na"*).

| Soort | Meldingen | Wat | Oordeel | Bestand |
|---|---|---|---|---|
| A | 44 | Een script in `scripts/` is de beheeropdracht van één module | Voorstel: `scripts/` per bestand verdelen; 43 scripts naar hun module, 4 blijven | [scripts.md](scripts.md) |
| B | 29 | Een heel bestand hoort bij een andere module (22 bestanden of groepen) | Voorstel: 11 overnemen, 7 besluit nodig, 4 niet overnemen | [hele-bestanden.md](hele-bestanden.md) |
| C | 57 | Een deel van een gedeeld bestand hoort bij een andere module | Geen wijziging van de indeling; het deel is al beschreven waar het hoort | [delen-van-gedeelde-bestanden.md](delen-van-gedeelde-bestanden.md) |
| D | 12 | Een bestand of functie wordt door veel modules gebruikt | Klopt met de code; besluit nodig over een eigen module voor gedeelde hulp | [gedeelde-hulp.md](gedeelde-hulp.md) |
| E | 15 | Opmerking zonder verplaatsing | Geen wijziging | [geen-wijziging.md](geen-wijziging.md) |

Het bewijs uit de code: [gebruik-per-bestand.md](gebruik-per-bestand.md) en [gebruik-per-script.md](gebruik-per-script.md).

## Hoe nagelopen

- Elke melding is gelezen en in één soort gezet. De soort van een melding is een keuze van Claude.
- Voor soort A, B en D is met `scripts/gebruik.py` uit de `import`-regels bepaald welke modules een bestand gebruiken en welke het zelf gebruikt.
- De genoemde bestanden zelf zijn niet door Claude gelezen en de regelnummers in de meldingen zijn niet gecontroleerd.
- Wat een schrijver meldt, komt uit zijn eigen lezing van de code; dat is een melding van een AI-agent en geen besluit.

## Wat Losseny moet besluiten

| # | Vraag | Antwoord |
|---|---|---|
| 1 | `scripts/` per bestand verdelen volgens [scripts.md](scripts.md)? | |
| 2 | De 11 verplaatsingen onder "Overnemen" in [hele-bestanden.md](hele-bestanden.md) doorvoeren? | |
| 3 | De 7 gevallen onder "Besluit nodig": per geval de module. | |
| 4 | Een eigen module voor gedeelde hulp onder `platform/`, of laten staan ([gedeelde-hulp.md](gedeelde-hulp.md))? | |
| 5 | In `aanpak/indeling.md` per gedeeld bestand de regels per module opnemen ([delen-van-gedeelde-bestanden.md](delen-van-gedeelde-bestanden.md))? | |
| 6 | Na een verplaatsing: de beschrijving laten mee verhuizen of de ontvangende module opnieuw laten schrijven? | |

## Logboek

- **21 december 2026** (Losseny vroeg, Claude schreef): eerste versie.
