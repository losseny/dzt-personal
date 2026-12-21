# Indeling nagelopen: de 157 meldingen van de schrijvers

> **Status:** alle vragen besloten en doorgevoerd op 21 december 2026 ([doorgevoerd.md](doorgevoerd.md)).

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Stand:** alle 157 meldingen uit [../verkeerd-ingedeeld.md](../verkeerd-ingedeeld.md) zijn ingedeeld in vijf soorten en per soort nagelopen. Op het besluit van Losseny van 21 december 2026 zijn `scripts/` per bestand verdeeld en de 11 verplaatsingen doorgevoerd in de indeling; de beschrijvingen in de modules zijn niet herschreven.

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
| 1 | `scripts/` per bestand verdelen volgens [scripts.md](scripts.md)? | Ja (besluit Losseny, 21 december 2026: *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). Doorgevoerd: [doorgevoerd.md](doorgevoerd.md) |
| 2 | De 11 verplaatsingen onder "Overnemen" in [hele-bestanden.md](hele-bestanden.md) doorvoeren? | Ja (zelfde besluit). Doorgevoerd; `werk/dubbel.mjs` staat bij `projecten` en `mail/cc-datum.js` is bij `mail-kern` gebleven |
| 3 | De 7 gevallen onder "Besluit nodig": per geval de module. | besluit Losseny, 21 december 2026: *"alles klopt"* op het advies van Claude: `werk/aanvulling.mjs` en `werk/toets-template.mjs` blijven bij `service`; `voorstel-toets.mjs` naar `mail-weging-en-concepten` (keuze van Claude op verzoek van Losseny: *"kies de meest logische"*); `jedag.js` naar `vandaag-en-dag`; `kantoor/vraag.mjs` en `kantoor/dzt-voor-het-team.md` naar `assistent-en-gesprek`; `kantoor/dashboardkeuze.mjs` en `kantoor/toets-dashboardkeuze.mjs` naar `home`; `mail/offertewijziging.mjs` naar `mail-weging-en-concepten`; `vandaag/takenlijst.mjs`, `vandaag/tekst.html` en `vandaag/tekst.js` blijven bij `vandaag-en-dag` |
| 4 | Een eigen module voor gedeelde hulp onder `platform/`, of laten staan ([gedeelde-hulp.md](gedeelde-hulp.md))? | Laten staan en per bestand noteren welke modules het gebruiken (besluit Losseny, 21 december 2026: *"alles klopt"* op het advies van Claude) |
| 5 | In `aanpak/indeling.md` per gedeeld bestand de regels per module opnemen ([delen-van-gedeelde-bestanden.md](delen-van-gedeelde-bestanden.md))? | Nee; het deel staat al beschreven in de module waar het hoort (besluit Losseny, 21 december 2026: *"alles klopt"* op het advies van Claude) |
| 6 | Na een verplaatsing: de beschrijving laten mee verhuizen of de ontvangende module opnieuw laten schrijven? | De oude beschrijving weghalen en alleen een verwijzing naar de nieuwe module laten staan (besluit Losseny, 21 december 2026: *"alles klopt"* op het advies van Claude) |

## Logboek

- **21 december 2026** (Losseny vroeg, Claude schreef): eerste versie.
- **21 december 2026** (besluit Losseny, 21 december 2026: *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*; Claude deed het): 55 bestanden verplaatst in `scripts/indeling.py` (43 scripts en 12 andere bestanden), met een sectie in het hoofdbestand van elke betrokken module en het overzicht [doorgevoerd.md](doorgevoerd.md).
- **21 december 2026** (besluit Losseny: *"alles klopt"* op het advies van Claude): vraag 3 tot en met 6 besloten; zie de tabel. Nog niet doorgevoerd. De module voor `voorstel-toets.mjs` is nog niet gekozen.
- **21 december 2026** (Losseny: *"kies de meest logische"* bij `voorstel-toets.mjs`; Claude deed het, met zes schrijvers met Opus): vraag 3 tot en met 6 doorgevoerd. De toewijzing in `scripts/indeling.py`, de beschrijvingen in de nieuwe modules, de oude beschrijvingen als verwijzing en de tabellen "Afbakening en bestanden" in alle betrokken modules; zie [doorgevoerd.md](doorgevoerd.md), sectie "Tweede ronde".
