# Opbouw: de code template voor de achterkant (NestJS)

> **Status:** voorstel; eerste versie gemaakt door Claude op 21 december 2026, **niet goedgekeurd**. Losseny, 21 december 2026: *"ik ben er nog niet helemaal fan van maar dat bespreek ik in een ander sessie"*
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [opbouw.md](opbouw.md), stap 5 van het plan van aanpak; open punt 16 in [../open-punten.md](../open-punten.md).

**Waarom dit bestand bestaat:** de template is het beginpunt van de code van v2. Hier staat waar hij staat, waar hij op gebaseerd is,
welke keuzes Claude zelf maakte en wat Losseny er nog van moet vinden.

## Waar

`~/Projects/templates/nestjs-api`, een eigen git-repo zonder remote (commit `935abf0`), buiten dzt-personal
(opdracht Losseny, 21 december 2026: *"maak hier een template van in een template folder buiten dzt personal"*).
De README in die map beschrijft de indeling, de opdrachten en per regel waar hij in de code zit.

## Het voorbeeld

Losseny wees naar `~/Documents/temp/temp-platform/core-service` (*"check eerst kort of dit volwaardig genoeg is voor onze project"*).

Oordeel van Claude (21 december 2026): goed als voorbeeld van de werkwijze, niet als template zoals het is.

| Wat | Bevinding |
|---|---|
| Goed | NestJS 11 met TypeORM en PostgreSQL; een vaste vorm per module (controller, service, repository, dto); één guard met rechten; migraties; een generator voor nieuwe modules |
| Past niet bij de regels | Entiteiten op één plek in plaats van per module; het schema past zich in ontwikkeling vanzelf aan; instellingen zonder controle; fouten via `console.log`; geen spoor van wijzigingen, geen klok, geen toets op de grens tussen modules |
| Niet overgenomen | ~~Het is productiecode van een ander bedrijf, met een `.env` met echte geheimen in de map. De template is schoon geschreven; uit die map is niets gekopieerd en er is niets in gewijzigd~~ Fout van Claude, verbeterd op 21 december 2026. Gezegd door Losseny: *"nee is geen productie code van een ander bedrjf is iets wat ik zelf heb geschreven"*; de `.env` was alleen voor lokaal gebruik |

## Keuzes van Claude, niet voorgelegd

Losseny vroeg: *"waarom heb je besloten om het in deze infrastructuur te doen??"* (21 december 2026). Deze keuzes maakte Claude zelf:

| # | Keuze | Waarom | Wat het anders maakt dan wat er lag |
|---|---|---|---|
| 1 | Een map per module met alles van die module erin; daarnaast een gedeeld deel `shared/` | De gewone vorm in NestJS en in het voorbeeld; past bij "elke module haar eigen datamodel" | [achterkant.md](achterkant.md) stelt vier lagen bovenaan voor (Domain, Application, Infrastructure, Presentation), elk met een map per module. De template houdt de lagen binnen de module. Dit is een afwijking van dat voorstel |
| 2 | De entiteit staat in de module | Anders kan elke module bij elke tabel (knelpunt in v1) | In het voorbeeld staan alle entiteiten in `database/entities` |
| 3 | Een eigen tabel van rol naar recht | Eenvoudig te lezen voor een junior | Het voorbeeld gebruikt CASL; dat kan rechten per regel, deze tabel niet |
| 4 | Het token zelf controleren, zonder Passport | De inlogdienst is nog niet gekozen ([../inloggen.md](../inloggen.md)) | Het voorbeeld gebruikt Passport met Auth0 |
| 5 | Engels in de code, Nederlands in de README en het commentaar | De coding conventions zeggen er nog niets over | |
| 6 | De plek `~/Projects/templates` en Docker voor de lokale database | Geen eerdere afspraak | |

TypeORM en PostgreSQL komen uit het voorbeeld en het besluit over de techniek ([../techniekkeuze.md](../techniekkeuze.md)).

## Gecontroleerd

- Bouwen, de linter en 13 toetsen slagen (21 december 2026).
- Uitgeprobeerd tegen een tijdelijke PostgreSQL: migratie, aanmaken, wijzigen, lijst en verwijderen via de API; een fout met een code
  zonder inlog, zonder recht, bij een lege titel en bij een onbekend veld; drie regels in het spoor van wijzigingen met de juiste
  gebruiker.
- Onderweg gevonden en hersteld: het spoor van wijzigingen schreef een spoor van zichzelf en bleef hangen.
- **Niet getest:** inloggen met een echt token, de Dockerfile, een achtergrondtaak die echt loopt.

## Wat er nog niet in zit

Toetsen tegen een echte database; rechten per regel; de aanroepen voor de voorkant maken uit de beschrijving van de API; een pipeline.

## Open

- Losseny bespreekt de template in een andere sessie. Tot dan is niets hiervan besloten.
- De twee grootste keuzes om te herzien: de vier lagen bovenaan (keuze 1) en CASL (keuze 3).
- [achterkant.md](achterkant.md) is nog voor C# geschreven en niet omgewerkt.
- De template voor de voorkant (Angular) en die voor Neryx zijn er nog niet.

## Tweede versie (21 december 2026)

Staat op `main` in `~/Projects/templates/nestjs-api` (commit `2a9d731`), samengevoegd op 21 december 2026 na akkoord van
Losseny: *"merge maar"*. De tabel
"Keuzes van Claude, niet voorgelegd" hierboven gaat over de eerste versie; dit geldt nu:

| Onderwerp | Wat | Van wie |
|---|---|---|
| Entiteiten | In `database/entities/<module>/`, met een toets dat alleen de eigen module ze gebruikt | Besluit Losseny, 21 december 2026: *"ik denk dat ik het dan toch op database/entities/<module>/"* |
| Gedeeld deel | `infrastructure/` in plaats van `shared/`, met `auth/` en `database/` ernaast | Besluit Losseny, 21 december 2026: *"ik denk dat ik infrastructure terug wil"*; `auth/` en `database/` ernaast is een keuze van Claude, naar `core-service` |
| Taal | Alles in de template in het Engels, ook de README en de foutmeldingen | Besluit Losseny, 21 december 2026: *"alles moet in het engels"* |
| Basisklassen | `BaseController` en `BaseService` met bladeren, filteren en sorteren, naar de opzet van `core-service` | Voorstel Claude, akkoord Losseny, 21 december 2026: *"dit is goed"* |
| Rechten | CASL, per rol en per regel, ook gecontroleerd bij aanmaken | Voorstel Claude, zelfde akkoord |

## Splitsing: algemene template en portaal (21 december 2026)

Besluit Losseny, 21 december 2026: *"het moet wel een algemene template zijn en niet een template gemaakt voor het portaal. kopieer
nestjs api naar dzt-portal-v2 en baseer een algemenere template daarvan"*.

| Wat | Waar | Inhoud |
|---|---|---|
| Het beginpunt van het portaal | `~/Projects/dzt-portal-v2`, eigen git-repo zonder remote (commit `b7658a4`); de plek is een keuze van Claude | De tweede versie volledig, met de tien regels |
| De algemene template | `~/Projects/templates/nestjs-api`, `main` (commit `d25c9bd`), samengevoegd op 21 december 2026 na akkoord van Losseny: *"merge maar"* | Zonder geld en duur, klok, achtergrondtaken, spoor van wijzigingen, vaste sleutels en een databaseschema per module; rollen `admin` en `user`. Wat eruit ging is een keuze van Claude |

## Nieuwste versies (21 december 2026)

Akkoord Losseny, 21 december 2026: *"akkoord postgres 19 als dat kan"*. In beide projecten op `main`,
samengevoegd op 21 december 2026 na akkoord van Losseny: *"oke merge"*.

| Wat | Was | Nu |
|---|---|---|
| NestJS | 11 | 12 |
| TypeORM | 0.3 | 1.1 |
| CASL | 6 | 7 |
| TypeScript | 5.9 | 6.0; 7 wordt nog niet ondersteund door NestJS Swagger en typescript-eslint |
| Node | 22 | 26 |
| PostgreSQL | 17 | 19 |
| Toetsen | Jest | Vitest, de standaard bij NestJS 12 (keuze van Claude) |
| Modulevorm | CommonJS | ES-modules, de standaard bij NestJS 12 (keuze van Claude) |

Gecontroleerd: de toetsen, de Dockerfile, de migraties en het inloggen met een zelf ondertekend token (niet met een echte inlogdienst).

## Indeling van dzt-portal-v2 (21 december 2026)

Besluit Losseny, 21 december 2026: *"ik wil de inhooud van dzt-portal-v2 in een core-service folder hebben en dan infrastructure folder
hebben zoals hier /Users/losseny/Documents/temp/temp-platform/infrastructure"*. Op `main` sinds commit `5c44f6e` (*"merge maar"*).

- `core-service/`: de achterkant.
- `infrastructure/`: Docker Compose voor lokaal werk met de core-service, PostgreSQL 19 en pgAdmin.
- Keuze van Claude: `web-frontend` en `kubernetes` uit het voorbeeld zijn weggelaten, omdat de voorkant er nog niet is en niet besloten
  is waar v2 draait.

## Bescherming tegen gehackte npm-pakketten (22 december 2026)

Gevraagd door Losseny, 22 december 2026: *"npm had iets met post scripts draaien dat hacks draaiden [...] als het goed i zijn oplossingen er
voor gevonden is dat iets wat we hier in kunnen zetten om veilig te houden"*. Akkoord op het samenvoegen: *"ja doe maar"*. In beide projecten
op `main`.

- Een pakket mag bij het installeren geen script draaien, tenzij het in `allowScripts` in `package.json` is toegestaan. Nu is alles geweigerd.
- Alleen versies van minstens 7 dagen oud (keuze van Claude).
- Alleen pakketten uit de npm-registry en alleen met npm 11.20 of nieuwer.
- Installeren met `npm ci`. De uitleg staat in de README van elk project.

## Achtergrondtaken met BullMQ en Valkey (22 december 2026)

Gevraagd door Losseny, 22 december 2026: *"nestjs heeft al iets met jobs. waarom gebruik je dat niet voor dzt-portal-v2?? hoeven we niet van
scratch iets te bouwen"* en *"je zou iets als valkey kunnen draaien als vervanging van redis"*. Akkoord op het voorstel: *"ja doe maar"*.
Alleen in `dzt-portal-v2`; op 22 december 2026 samengevoegd met `main` (*"merge maar"*).

- `@nestjs/bullmq` met Valkey 9 vervangt de eigen `JobRunner`, de tabel `job_state` en `@nestjs/schedule`.
- Bekeken alternatief: BullMQ op PostgreSQL. Werkte in een proef ook en vraagt geen extra server, maar bestaat pas sinds juli 2026.
- Een taak kan twee keer draaien en moet daartegen kunnen. Waar een taak was gebleven, staat in een tabel van de module zelf.
- Valkey moet op de eigen server zijn gegevens op schijf bewaren en een wachtwoord hebben.
- `daily-report` is de voorbeeldtaak. De regels staan in de README van `core-service`.

## Logboek

- **21 december 2026** (Losseny vroeg, Claude bouwde en schreef): eerste versie van de template en dit bestand.
- **21 december 2026** (Losseny besloot, Claude bouwde en schreef): tweede versie op een aparte branch; de fout over de herkomst van `core-service` verbeterd.
- **21 december 2026** (Losseny besloot, Claude bouwde en schreef): gesplitst in een algemene template en het beginpunt van het portaal.
- **21 december 2026** (akkoord Losseny, Claude bouwde en schreef): beide projecten naar de nieuwste versies.
- **21 december 2026** (Losseny besloot, Claude bouwde en schreef): `dzt-portal-v2` opgedeeld in `core-service/` en `infrastructure/`.
- **22 december 2026** (Losseny vroeg, Claude bouwde en schreef): bescherming tegen gehackte npm-pakketten in beide projecten.
- **22 december 2026** (Losseny vroeg, Claude bouwde en schreef): achtergrondtaken in `dzt-portal-v2` met BullMQ en Valkey.
