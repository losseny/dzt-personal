# Roadmap: het doel van v2

> **Status:** antwoorden van Losseny vastgelegd (twee rondes); nog niet uitgewerkt
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md).

**Waarom dit bestand bestaat:** het plan van aanpak begint bij het doel van v2 (advies van Claude, 21 december 2026). Losseny gaf op
drie vragen antwoord: waarom een v2, wat moet v2 kunnen en voor wie is het.

## 1. Waarom een v2

Losseny, 21 december 2026: *"ja werkt oke, maar niet helemaal. Heel veel bugs, en de code heeft gee enkel structuur en kan onmogelijk
goed worden onderhoud. Kort het moet beter in alle gevallen. Ook moet dit waarschijnlijk naar de cloud op een bepaald punt. Dus daar
moeten we ook rekeining mee houden."*

| Punt | Wat Losseny zei | Wat de ontleding van v1 erover zegt |
|---|---|---|
| Veel bugs | *"Heel veel bugs"* | De ontleding vond 997 knelpunten in 55 modules: [knelpunten-v1/knelpunten-v1.md](knelpunten-v1/knelpunten-v1.md), ingedeeld in thema's in [knelpunten-v1/themas.md](knelpunten-v1/themas.md). Een voorbeeld: de knop Vraag Chief op de Je dag-kaart doet niets (knelpunt 19 van vandaag-en-dag). |
| Geen structuur, niet te onderhouden | *"de code heeft gee enkel structuur en kan onmogelijk goed worden onderhoud"* | Voorbeelden uit de ontleding: `server.mjs` bevat routes en achtergrondtaken van bijna elke module en `app.js` (10.624 regels) schermen van bijna elk domein ([../v1/aanpak/indeling.md](../v1/aanpak/indeling.md), sectie Gedeelde bestanden). Twaalf hulpbestanden worden door veel modules gebruikt. |
| Beter in alle gevallen | *"Kort het moet beter in alle gevallen"* | |
| Naar de cloud | *"waarschijnlijk naar de cloud op een bepaald punt. Dus daar moeten we ook rekeining mee houden"* | Hoe v1 nu draait (eigen server, geplande taken, back-ups) staat in de module uitrol-en-bewaking ([../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md](../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md)). Wanneer en welke cloud: `[onbekend]`. |

## 2. Wat v2 moet kunnen

Losseny, 21 december 2026: *"alles wat v1 kan en meer. De meer komt later wel bij."*

- Het uitgangspunt is alles wat v1 kan: de 1976 functionaliteiten in [../v1/index/index.md](../v1/index/index.md).
- Wat er later bij komt, is nog niet benoemd.

## 3. Voor wie

Losseny, 21 december 2026: *"wij het team zelf en my dzt voor de klant en neryx moet toegang hebben om zijn meldingen te af te zetten
en alles wat neryx met het portaal nu doet en meer"*

| Gebruiker | Wat Losseny zei | Stand in v1 |
|---|---|---|
| Het team | *"wij het team zelf"* | Het portaal en Command; de rollen en rechten staan in de module identiteit. |
| De klant, via Mijn DZT | *"my dzt voor de klant"* | Het klantportaal Mijn DZT (module klantportaal). |
| Neryx | *"neryx moet toegang hebben om zijn meldingen te af te zetten en alles wat neryx met het portaal nu doet en meer"* | Zie hieronder. |

### Meldingen van Neryx als tickets

Losseny, 21 december 2026: *"Meldingen, storingen en adnere dingen van neryx komen als tickets binnen in het portaal zo weten wij of een
camera niet werkt of dat er iets mis is. Maar ik weet niet zeker hoe, dus hier moeten we rekening mee houden"*.

Hoe het in v1 gaat, volgens de ontleding: een monitoringmail van Neryx of van de watchtower van Neryx komt binnen als supportmail. De
intake herkent hem aan het onderwerp. Een storing (offline of "not recording in Milestone") of een systeemmelding wordt geen los ticket
maar een melding bij het apparaat. Dezelfde melding wordt samengevoegd; na 24 uur stilte begint een nieuwe reeks. Dit gebeurt in de
eigen intake en in de brug uit Linear, achter de flag `werk.storing` (aan). Zie SVC-35
([../v1/modules/werk/service/functionaliteiten/storingen/](../v1/modules/werk/service/functionaliteiten/storingen/)) en de knelpunten
3 tot en met 5 van Service (onder meer: een bericht dat een apparaat weer online is bestaat niet, en de klant volgt uit woorden in de
locatie).

### Toegang van Neryx

Losseny, 21 december 2026: *"ik denk sleutel per box is het best toch??"*. Zo werkt het in v1 al: elke box heeft per project een eigen
sleutel, die op de server wordt aangemaakt en ingetrokken (PDO-46). Voorkeur van Losseny, nog geen besluit.

### Wat Neryx nu met het portaal doet (v1)

Gezocht door Claude in de ontleding van v1 op 21 december 2026. In v1 heeft Neryx geen inlog of rol; Neryx werkt als systeem.

- **De Neryx-box** op het netwerk van een klant heeft per project een eigen sleutel (kop `x-dzt-neryx`, hooguit 60 verzoeken per uur).
  Hij leest de documentatie van de apparaten van zijn project (PDO-43) en meldt wat hij op het netwerk ziet (PDO-44). Het team voegt een
  gevonden apparaat toe of negeert het (PDO-45). Een box wordt op de server met een script aangemaakt of ingetrokken (PDO-46). Beide
  delen staan achter een flag die uit staat; of ze in productie aan staan, is `[onbekend]`.
- **Monitoringmail:** mails van Neryx en van de watchtower van Neryx worden in Service herkend als storing of systeemmelding op een
  apparaat (SVC-35).
- **Care:** de Care-reis heeft het moment "Draait Neryx al?" (CAR-10), checklistpunten voor de Neryx-client en Neryx-meldingen (CAR-13),
  twee onboardingmails die in v1 niet verstuurd worden (CAR-17) en storingen gezien door Neryx in het rapport (CAR-18, CAR-23).
- **Sales:** de calculatie van een Care- of NERYX-abonnement (OFF-09) en de aanvragen via het formulier op neryx.io (KNS-36, KNS-37).
- **Briefing:** de tegel NERYX staat altijd op "niet gekoppeld" (ASS-06).

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Wat bedoel je met *"zijn meldingen af te zetten"*: dat Neryx zijn meldingen (storingen) in het portaal kan plaatsen, of iets anders? In v1 komen meldingen van Neryx binnen als mail (SVC-35). | Losseny | Meldingen, storingen en andere dingen van Neryx komen als tickets binnen; hoe precies weet Losseny niet zeker (21 december 2026). Zie "Meldingen van Neryx als tickets". Blijft open: hoe het in v2 moet gaan |
| 2 | Moet Neryx in v2 een eigen toegang krijgen naast de box-sleutel per project? | Losseny | Voorkeur: een sleutel per box, zoals in v1 (21 december 2026: *"ik denk sleutel per box is het best toch??"*). Geen besluit |
| 3 | Wat zijn de belangrijkste dingen die in v1 niet goed werken, naast de algemene bugs? | Losseny | Niets specifieks; *"kan je dat niet uot de analyse halen?? In ieder geval moet alles soort van beter"* (21 december 2026). Uit de analyse gehaald: [knelpunten-v1/](knelpunten-v1/knelpunten-v1.md) |
| 4 | Naar de cloud: is er al een voorkeur of een moment? | Losseny | Nog niet bepaald (21 december 2026). Later die dag: voorlopig on-prem, zoals Dennie wil; het echte besluit volgt na het onderzoek van Losseny ([uitgangspunten.md](uitgangspunten.md), besluit 2) |

## Logboek

- **21 december 2026** (Losseny antwoordde op drie vragen van Claude; Claude schreef): eerste versie, met wat de ontleding van v1 over
  Neryx zegt.
- **21 december 2026** (Losseny antwoordde op de vier open vragen; Claude schreef): de antwoorden, hoe meldingen van Neryx in v1 binnenkomen en de link naar het overzicht van de knelpunten.
