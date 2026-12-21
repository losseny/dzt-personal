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
| Niet overgenomen | Het is productiecode van een ander bedrijf, met een `.env` met echte geheimen in de map. De template is schoon geschreven; uit die map is niets gekopieerd en er is niets in gewijzigd |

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

## Logboek

- **21 december 2026** (Losseny vroeg, Claude bouwde en schreef): eerste versie van de template en dit bestand.
