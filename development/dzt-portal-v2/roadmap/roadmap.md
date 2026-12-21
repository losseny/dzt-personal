# Roadmap: plan van aanpak voor DZT-portaal v2

> **Status:** de stappen 1 tot en met 6 zijn besloten; stap 7 is een voorstel
> **Bijgewerkt tot:** 21 december 2026

**Stand:** het plan van aanpak voor het portaal is op de stappen 1 tot en met 6 besloten: de uitgangspunten, de overgang, de afbakening
van alle 55 modules, de techniek (NestJS, Angular, PostgreSQL) en 18 milestones met 353 features. Stap 7 (risico's en open punten) is
een voorstel. Open: de uitwerking van de achterkant (wacht op de NestJS-template), de inlogdienst en on-prem (na het voorstel voor
Dennie) en wat in [open-punten.md](open-punten.md) staat.

**Waarom dit bestand bestaat:** gezegd door Losseny, 21 december 2026: *"ik wil ook een roadmap forlder hebben waar we de dan een
plan van aanpak samenstellen voor de v2"*.

**Waar het op bouwt:** de ontleding van v1 in [../v1/v1.md](../v1/v1.md): de modules, de index van alle functionaliteiten en per module
de bestanden `knelpunten.md`, `verschillen-documentatie-en-code.md` en `open-vragen.md`.

**Afbakening:** de roadmap van de eigen software en de onderbouwing voor de WBSO staan in `~/Projects/roadmap` (`CLAUDE.md` §1). Of
het plan van aanpak voor v2 daar ook een plek krijgt, is niet besloten `[onbekend]`.

## Plan

Goedgekeurd door Losseny op 21 december 2026 (*"ja is goed"*); stap 4 is later die dag vervallen als losse stap. Per stap een voorstel van Claude, een besluit van Losseny en een eigen bestand.

| Stap | Onderdeel | Wat we beslissen | Stand | Bestand |
|---|---|---|---|---|
| 1 | Uitgangspunten | Wie beslist, wie bouwt, cloud of on-prem, wat er wanneer ligt | besloten op elf punten; één vraag open | [uitgangspunten.md](uitgangspunten.md) |
| 2 | Overgang | In één keer vervangen of module voor module naast v1; hoe we bijhouden wat v1 na het meetpunt verandert | besloten op vier punten; drie vragen open | [overgang.md](overgang.md) |
| 3 | Afbakening | Per module: gaat hij mee zoals hij is, anders of niet | besloten voor alle 55 modules; één vraag open | [afbakening/afbakening.md](afbakening/afbakening.md) |
| ~~4~~ | ~~Ontwerpregels~~ | ~~Per thema van de knelpunten wat v2 anders moet doen~~ | vervallen als losse stap (Losseny, 21 december 2026: *"Ik denk dat stap 4 niet nu moet toch?? dat kan bij het plannen en oppaken van het werk zelf"*). De regels komen bij het oppakken van het werk, per feature; de paar regels die de code templates raken gaan mee in stap 5 | |
| 5 | Techniek en opbouw | C# met Angular, de lagen, het inloggen, de koppeling voor agents en Neryx | besloten, op de achterkant na: die wordt omgewerkt naar NestJS zodra de template van Losseny er is | [opbouw/opbouw.md](opbouw/opbouw.md) |
| 6 | Milestones, features en tasks | Welke module eerst, wat hangt waarvan af en per milestone wanneer hij klaar is | besloten: 18 milestones en 353 features; alle 1946 functionaliteiten van v1 die meegaan staan bij precies één feature; 82 twijfelgevallen open | [milestones/milestones.md](milestones/milestones.md) |
| 7 | Risico's en open punten | Wat kan misgaan en wie beslist erover | voorstel: twaalf risico's en achttien open punten; nog door te nemen | [risicos.md](risicos.md), [open-punten.md](open-punten.md) |

## Wat hier staat

Een bestand per onderwerp, met dit bestand als lijst van wat er in de map staat.

| Onderwerp | Stand | Bestand |
|---|---|---|
| De risico's (stap 7) | voorstel, nog door te nemen | [risicos.md](risicos.md) |
| Alle open punten op één plek (stap 7) | overzicht | [open-punten.md](open-punten.md) |
| De milestones en features (stap 6) | besloten (21 december 2026) | [milestones/milestones.md](milestones/milestones.md) |
| Techniek en opbouw (stap 5) | besloten, op de achterkant na (21 december 2026) | [opbouw/opbouw.md](opbouw/opbouw.md) |
| De afbakening per module (stap 3) | besloten (21 december 2026) | [afbakening/afbakening.md](afbakening/afbakening.md) |
| De overgang van v1 naar v2 (stap 2) | besloten: per module met een eigen datamodel (21 december 2026) | [overgang.md](overgang.md) |
| Voorstel voor een regel in de `CLAUDE.md` van v1 | voorstel, niet voorgelegd aan Dennie | [overgang-regel-voor-v1.md](overgang-regel-voor-v1.md) |
| De uitgangspunten (stap 1) | besloten op elf punten (21 december 2026) | [uitgangspunten.md](uitgangspunten.md) |
| De eisen voor v2: een korte lijst van twaalf, uit wat Losseny zei of besloot | besloten (21 december 2026) | [eisen.md](eisen.md) |
| Het doel van v2: waarom, wat en voor wie | eerste antwoorden van Losseny, nog niet uitgewerkt | [doel.md](doel.md) |
| De knelpunten van v1: 997 uit de ontleding, met een indeling in thema's | overzicht, geen oplossingen | [knelpunten-v1/knelpunten-v1.md](knelpunten-v1/knelpunten-v1.md) |
| Een assistent in het portaal (mail, tickets, meelezen, alles beantwoorden) | opzet met drie agents; twee besluiten (21 december 2026) | [assistent.md](assistent.md) |
| Inloggen in v2 (Auth0 of zelf hosten) | uitgesteld tot na het voorstel over on-prem | [inloggen.md](inloggen.md) |
| Het portaal in drie delen (algemeen, Mijn DZT, ontwikkeling) | besloten: drie portalen op één systeem (21 december 2026) | [drie-portalen.md](drie-portalen.md) |
| De chat op het niveau van Discord | wens van Losseny, niet besproken | [chat.md](chat.md) |
| De keuze van de techniek | besloten: NestJS met Angular en PostgreSQL (21 december 2026) | [techniekkeuze.md](techniekkeuze.md) |

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Waar beginnen we het plan van aanpak mee? | Losseny | Met het doel (advies van Claude, 21 december 2026; Losseny beantwoordde de drie vragen). Zie [doel.md](doel.md) |

## Logboek

- **21 december 2026** (Losseny vroeg, Claude schreef): map en startbestand.
- **21 december 2026** (Losseny: *"leg dit even vast in roadmap"*; Claude schreef): [techniekkeuze.md](techniekkeuze.md).
- **21 december 2026** (Losseny antwoordde op de vragen waarom, wat en voor wie; Claude schreef): [doel.md](doel.md).
- **21 december 2026** (Losseny antwoordde op de open vragen en noemde twee wensen; Claude schreef): [assistent.md](assistent.md), [chat.md](chat.md) en het overzicht [knelpunten-v1/](knelpunten-v1/knelpunten-v1.md) met `v1/scripts/knelpunten.py`.
- **21 december 2026** (Losseny: *"maak een korte lijst eisen voor v2"*; Claude schreef): [eisen.md](eisen.md).
- **21 december 2026** (besluit Losseny: *"dit is goed"*): de eisen in [eisen.md](eisen.md) goedgekeurd.
- **21 december 2026** (besluiten Losseny; Claude schreef): het plan in zeven stappen en [uitgangspunten.md](uitgangspunten.md); eis 3 vervangen door on-prem, voorlopig.
- **21 december 2026** (Losseny antwoordde en vroeg om een mening; Claude schreef): de besluiten 9 tot en met 11 in [uitgangspunten.md](uitgangspunten.md) en [drie-portalen.md](drie-portalen.md).
- **21 december 2026** (Losseny antwoordde en vroeg om een mening over Auth0; Claude schreef): [inloggen.md](inloggen.md) en de antwoorden in [drie-portalen.md](drie-portalen.md).
- **21 december 2026** (besluiten Losseny; Claude schreef): drie portalen op één systeem, het eigen onderdeel voor tasks later, inloggen uitgesteld.
- **21 december 2026** (besluiten Losseny; Claude schreef): stap 2 in [overgang.md](overgang.md), met het voorstel [overgang-regel-voor-v1.md](overgang-regel-voor-v1.md).
- **21 december 2026** (Losseny vroeg Claude de afbakening zelf te doen; Claude schreef): [afbakening/](afbakening/afbakening.md), een voorstel voor alle 55 modules.
- **21 december 2026** (besluit Losseny; Claude schreef): de afbakening besloten; offboarding gaat mee.
- **21 december 2026** (Losseny; Claude schreef): de afbakening herzien (wat voor één persoon is gebouwd gaat mee; facturen kernmodule) en stap 4 vervallen als losse stap.
- **21 december 2026** (Claude schreef, op de werkwijze van stap 3): [opbouw/](opbouw/opbouw.md), een voorstel voor de techniek en de opbouw met twaalf vragen.
- **21 december 2026** (besluit Losseny: *"oke nou dan zit het vast"*; Claude schreef): de techniek: NestJS met Angular en PostgreSQL.
- **21 december 2026** (besluit Losseny: *"akkoord"*; Claude schreef): stap 5 besloten, op de uitwerking van de achterkant na.
- **21 december 2026** (Losseny: *"akkoord"* op de aanpak; Claude schreef de indeling en het script, twaalf schrijvers met Opus schreven de features): [milestones/](milestones/milestones.md), 18 milestones en 353 features.
- **21 december 2026** (besluit Losseny: *"nee akkoord"*; Claude schreef): de milestones en features besloten; stap 7 als voorstel in [risicos.md](risicos.md) en [open-punten.md](open-punten.md).
- **21 december 2026** (Losseny vroeg, Claude bouwde): eerste versie van de code template voor de achterkant in `~/Projects/templates/nestjs-api`; voorstel, niet goedgekeurd (*"ik ben er nog niet helemaal fan van"*). Zie [opbouw/template-nestjs.md](opbouw/template-nestjs.md).
