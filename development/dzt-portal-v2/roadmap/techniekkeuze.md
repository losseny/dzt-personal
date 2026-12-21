# Roadmap v2: de keuze van de techniek

> **Status:** overweging, niet besloten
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
| 1 | Wordt het C# met Angular voor v2 van het portaal? | Losseny | |
| 2 | Wie bouwt en onderhoudt v2: Losseny zelf, met het team, met AI-agents? | Losseny | Jona en Losseny, met AI (21 december 2026; [uitgangspunten.md](uitgangspunten.md), besluit 6). Of Jona C# en Angular kent: `[onbekend]` |
| 3 | Moet Dennie over de techniek meebeslissen? | Losseny | |
| 4 | Geldt de keuze ook voor Neryx, of blijft Neryx in zijn eigen techniek? | Losseny | |

## Logboek

- **21 december 2026** (Losseny vroeg, Claude schreef): eerste versie, na het bekijken van `~/Projects/inspirations` en globaal van
  de repo's van Neryx.
