# Roadmap v2: de keuze van de techniek

> **Status:** besloten (Losseny, 21 december 2026): NestJS met Angular en PostgreSQL
> **Bijgewerkt tot:** 21 december 2026

**Stand:** Losseny denkt aan C# met Angular voor v2 van het portaal. Claude vindt dat voor het portaal een goede keuze, omdat
Losseny er zelf in werkt, met een paar punten om bij het plan van aanpak te beslissen. Er is niets besloten.

**Waarom dit bestand bestaat:** gezegd door Losseny, 21 december 2026: *"ik zat te denken om c# en angular te gebruiken voor de v2
portaal, als je kijkt naar wat we nu hebben is dat een slimme keuze of raad je iets anders aan"*; daarna: *"leg dit even vast in
roadmap"*.

## Wat v1 is (gevonden door Claude, uit de ontleding)

Bron: [../v1/v1.md](../v1/v1.md) en `docs/ARCHITECTURE.md` van de repo op het meetpunt.

- Eén Node-proces zonder raamwerk, met een eigen router; de schermen zijn gewoon JavaScript zonder bouwstap.
- PostgreSQL 17 met 349 tabellen; 86 achtergrondtaken; 749 routes; 1980 functionaliteiten in 55 modules.
- Productie draait op Windows (de geheimenstore van Windows, PowerShell voor taken en herstart).
- 109 tools voor Claude en aanroepen van de Claude-opdrachtregel; zeven servicewerkers en een offline wachtrij.
- Code die zowel in de browser als op de server draait (bijvoorbeeld `jedag.js`, gebruikt door `vandaag/moment.mjs` en `vandaag/open.mjs`).
- Schermbestanden van 5.087 regels (`werk/scherm.js`) en 10.624 regels (`app.js`).

## Wat Losseny al in deze techniek heeft gebouwd (gevonden door Claude, 21 december 2026)

In `~/Projects/inspirations`, globaal bekeken (de mappen, de projectbestanden en de pakketten; de code zelf is niet gelezen):

| Project | Laatste commit | Wat |
|---|---|---|
| `dotnet-extreme` | 8 oktober 2024 | Reserveringssysteem in .NET 8: de lagen Domain, Application, DataInfrastructure en Presentation; Entity Framework Core met PostgreSQL; FluentValidation; AutoMapper; toetsen met NUnit; Docker Compose. 78 C#-bestanden |
| `PitaQueen-Backend-V3` | 23 oktober 2023 | Dezelfde lagen in .NET 7, met MediatR en migraties van Entity Framework. 73 C#-bestanden |
| `pitaqueen-frontend-v4` | 12 september 2024 | Angular 18 met Angular Material, Tailwind en Luxon; opgebouwd in atoms, molecules, organisms, templates en pages. 59 TypeScript-bestanden |

## Advies van Claude (voorstel, 21 december 2026)

**C# met Angular is voor het portaal een goede keuze.** Redenen:

- Losseny kent de techniek en heeft er de opbouw in lagen al in gemaakt. Dat weegt zwaarder dan de nadelen hieronder.
- Entity Framework met PostgreSQL sluit aan op de database van v1.
- Lagen, een domeinmodel met eigen toetsen en validatie op één plek lossen een probleem van v1 op: de regels over geld, uren en
  rechten staan nu verspreid door routes en schermbestanden.
- .NET heeft vaste voorzieningen voor achtergrondwerk en draait op Windows, waar productie al staat.
- Angular dwingt één opbouw af voor veel schermen met formulieren en rollen en heeft ondersteuning voor een servicewerker.

**Punten om te beslissen bij het plan van aanpak:**

| # | Punt | Toelichting |
|---|---|---|
| 1 | Hoe zwaar de opbouw wordt | De voorbeelden zijn klein. MediatR en AutoMapper voor elke kleinigheid maken een systeem met 349 tabellen stroperig |
| 2 | Code die nu in browser en server draait | Met twee talen moet zulke logica dubbel of helemaal naar de server |
| 3 | De kant van Claude | 109 tools en de aanroepen van de Claude-opdrachtregel zijn nu JavaScript. Het kan in C#, maar is meer eigen werk |
| 4 | Offline | De wachtrij met "mijn versie of hun versie" blijft maatwerk |
| 5 | De kleine losse schermen | Angular is zwaar voor het kantoorscherm en de klantpagina's |

**Het alternatief dat is afgewogen:** TypeScript aan beide kanten (bijvoorbeeld NestJS met Angular). Dat is te verkiezen als v2 vooral
door AI-agents wordt gebouwd zoals v1 en niemand in het team sterk is in C#. Dat laatste geldt niet voor Losseny.

**Het grootste risico is niet de taal:** wat van de 1980 functionaliteiten naar v2 gaat, bepaalt het werk veel meer dan de keuze
tussen deze twee.

## NestJS als alternatief voor de achterkant

Losseny, 21 december 2026: *"wat denk je over nestjs??"*. Eerder die dag zei hij een template voor NestJS te hebben, voor het geval het
toch NestJS wordt ([uitgangspunten.md](uitgangspunten.md), besluit 7). Advies van Claude (voorstel, 21 december 2026; uit algemene
kennis, niet nagezocht; de template van Losseny is nog niet gezien):

| | NestJS (TypeScript) | C# |
|---|---|---|
| Taal | Dezelfde als de voorkant (Angular): regels voor het keuren van invoer en de vorm van gegevens zijn te delen tussen scherm en server. Raakt het thema "dezelfde regel op meer plekken" (80 knelpunten) | Twee talen; wat nu in browser en server draait moet dubbel of naar de server |
| Leren | Modules en services werken zoals in Angular; één manier van denken voor een junior | Een tweede taal en een tweede raamwerk |
| Agents | De tools voor Claude in v1 zijn JavaScript; bibliotheken voor agents zijn in TypeScript het verst | Kan, maar meer eigen werk |
| Geld en regels | Minder streng af te dwingen | Waardeobjecten die zichzelf controleren, zoals in `dotnet-extreme` |
| Database | Keuze uit meerdere bibliotheken | Entity Framework als standaard, door Losseny al gebruikt met PostgreSQL |
| Achtergrondwerk (86 taken in v1) | Voor zwaardere wachtrijen meestal een extra onderdeel dat on-prem ook beheerd moet worden | Een vaste voorziening |
| Aansluiting | Het dashboard en de apps van Neryx zijn ook TypeScript | Milestone is .NET |

- Is Losseny in beide ongeveer even sterk, dan heeft NestJS met Angular bij dit project een lichte voorkeur: één taal over drie
  portalen, een junior in het team en veel werk aan agents.
- Is hij in C# duidelijk sterker, dan C#.
- De drie portalen op één kern, de afbakening, de overgang per module, PostgreSQL en de tien regels voor de template blijven bij beide
  gelijk; alleen de invulling van de achterkant verandert ([opbouw/achterkant.md](opbouw/achterkant.md)).

Claude raadde eerder C# aan omdat Losseny erin werkt; dat argument is zwakker nu hij ook een template voor NestJS heeft.

## Het besluit

| Datum | Besluit | Wie |
|---|---|---|
| 21 december 2026 | V2 van het portaal: NestJS (achterkant), Angular (voorkant), PostgreSQL (database) | Losseny (*"oke nou dan zit het vast"*, op het advies van Claude, nadat hij over NestJS vergeleken met C# zei: *"even goed, misschen zelfs beter"*) |

Waar de template op moet letten nu het TypeScript is (advies Claude): waardeobjecten voor geld en tijd en strenge instellingen van de
taal, omdat TypeScript minder afdwingt dan C#; één bibliotheek voor de database; een vaste vorm voor een achtergrondtaak met de stand in
de database.

De overweging over C# hierboven is blijven staan als herkomst.

## Neryx (gevonden door Claude, 21 december 2026; globaal bekeken)

Neryx hoort niet bij deze roadmap, maar Losseny wil het ook voorbereiden op v2 en de keuze hangt samen.

| Repo | Wat | Techniek |
|---|---|---|
| `neryx` | Server, agent op de Windows-servers bij klanten, toetsen, migraties | Python (86.900 regels): FastAPI, SQLAlchemy, Alembic, PostgreSQL |
| `neryx`, map `dashboard/` | Het dashboard | TypeScript met React (107 bestanden, ruim 15.000 regels) |
| `neryx`, map `app/` | Een desktop-app in twee uitvoeringen uit één codebase, met een webvariant | JavaScript met Electron (29 bestanden) |
| `neryx-guardian` | De app voor klanten | TypeScript met React Native en Expo |
| `neryx-client-guardian` | Klein | Vooral PowerShell, twee C#-bestanden |
| `neryx-plans` | Plannen en onderzoek | Geen code |

- Neryx is Python voor de kern en JavaScript of TypeScript voor alles wat een mens ziet.
- Een overstap naar C# en Angular is daar geen nieuwe versie maar een herbouw van vier onderdelen in drie technieken, van een
  systeem dat in productie bij klanten draait. Dat Milestone .NET is en de agent op Windows draait, pleit er inhoudelijk wel voor.
- Voorstel van Claude: die keuze pas maken na het ontleden van Neryx.
- Wordt het portaal C# met Angular en blijft Neryx zoals het is, dan staan er drie technieken naast elkaar: Python, React en .NET.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Wordt het C# met Angular voor v2 van het portaal? | Losseny | Nee: NestJS met Angular en PostgreSQL (besluit, 21 december 2026) |
| 5 | Hoe goed kent Losseny NestJS vergeleken met C#? | Losseny | *"even goed, misschen zelfs beter"* (21 december 2026) |
| 2 | Wie bouwt en onderhoudt v2: Losseny zelf, met het team, met AI-agents? | Losseny | Jona en Losseny, met AI (21 december 2026; [uitgangspunten.md](uitgangspunten.md), besluit 6). Of Jona C# en Angular kent: `[onbekend]` |
| 3 | Moet Dennie over de techniek meebeslissen? | Losseny | Nee: alles wat met de code te maken heeft bepaalt Losseny ([uitgangspunten.md](uitgangspunten.md), besluit 1) |
| 4 | Geldt de keuze ook voor Neryx, of blijft Neryx in zijn eigen techniek? | Losseny | |

## Logboek

- **21 december 2026** (Losseny vroeg, Claude schreef): eerste versie, na het bekijken van `~/Projects/inspirations` en globaal van
  de repo's van Neryx.
- **21 december 2026** (Losseny vroeg naar NestJS; Claude schreef): de vergelijking tussen NestJS en C# voor de achterkant.
- **21 december 2026** (besluit Losseny: *"oke nou dan zit het vast"*; Claude schreef): NestJS met Angular en PostgreSQL.
