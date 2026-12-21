# Opbouw: wat Losseny al in deze techniek bouwde

> **Status:** gevonden door Claude, 21 december 2026 (de code gelezen, niet uitgevoerd)
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [opbouw.md](opbouw.md).

**Waarom dit bestand bestaat:** de code templates worden gemaakt uit de projecten in `~/Projects/inspirations`
([../uitgangspunten.md](../uitgangspunten.md), besluit 7). Dit is wat daarin staat, zodat het voorstel voor de opbouw aansluit op de
manier van werken van Losseny.

## De achterkant: twee projecten, twee stijlen

| | `dotnet-extreme` (.NET 8, oktober 2024) | `PitaQueen-Backend-V3` (.NET 7, oktober 2023) |
|---|---|---|
| Lagen | Domain, Application, DataInfrastructure, Presentation | Domain, Application, Infrastructure, Presentation |
| Wie kent wie | Presentation kent Application; Application kent DataInfrastructure en Domain; DataInfrastructure kent Domain | Presentation kent Infrastructure en Application; Application kent Infrastructure |
| Een handeling | Een service met een interface (`ReserveringService`) die een repository aanroept (`ReserveringRepository`) | Een command met een handler via MediatR, die rechtstreeks met de databasecontext werkt |
| Domein | Entiteiten met private setters, waardeobjecten als `record` met controle bij het maken, een factory | Entiteiten, waardeobjecten, een factory voor de kalender |
| Database | Entity Framework Core met Npgsql (PostgreSQL), een configuratie per entiteit, seeders, één migratie | Hetzelfde |
| Omzetten naar DTO | AutoMapper met eigen hulpfuncties (`MapTo`, `MapToListDataTransferObjects`) | Hetzelfde |
| Invoer keuren | FluentValidation staat als pakket in het project | Hetzelfde |
| Elke laag meldt zichzelf aan | `AddDataServices`, `AddApplicationServices`, `AddPresentationServices` | `ConfigureServices` per laag |
| Buiten het systeem | Een `IAgent` die een andere dienst aanroept (Flurl), met een nep-uitvoering | |
| Toetsen | NUnit, FluentAssertions en Moq: het domein en de services | NUnit: het domein |
| Draaien | Docker Compose, Swagger | Docker, Swagger |

## De voorkant: `pitaqueen-frontend-v4` (Angular 18, september 2024)

- Losse componenten zonder modules (`app.config.ts`, `provideRouter`), met pagina's die pas laden als je ze opent (`loadChildren`).
- Componenten in vijf lagen: `atoms`, `molecules`, `organisms`, `templates` en `pages`, met daarnaast `layouts`.
- `core/services` met een algemene basis voor het praten met de achterkant (`BaseRestAPIService`, met filteren, sorteren en bladeren) en
  per onderwerp een service die daarvan erft.
- Angular Material en CDK, Tailwind, Luxon voor datums en `class-transformer` voor het omzetten van antwoorden naar klassen.
- Een `SecurityService` als plek voor het inloggen.

## Wat in de voorbeelden staat en in het portaal anders moet

Waarnemingen bij de code, omdat het portaal veel groter is en in productie draait. Geen oordeel over de voorbeelden: het zijn kleine
projecten.

| Waarneming | Waar | Waarom het in het portaal telt |
|---|---|---|
| De tijd komt uit `DateTime.Now` in een object dat maar één keer bestaat | `dotnet-extreme`, `Application/Common/Behaviours/ChronosBehaviour.cs` | Regels over weken, termijnen en vervaldata zijn dan niet te toetsen op een gekozen dag |
| Een vast id in de code | `PitaQueen-Backend-V3`, `CreateStaffAvailabilityCommand.cs` (`_temporaryId`) | "Vaste namen, adressen en waarden in de code" is in v1 een thema met 70 knelpunten |
| Een fout als algemene `Exception` met een tekst | `dotnet-extreme`, `ReserveringService.CreateReservation` | Het scherm kan dan niet zien welke fout het is |
| De controller erft van `ControllerBase` en niet van de eigen `ApiControllerBase` | `dotnet-extreme`, `ReservationController.cs` | Een gedeelde basis werkt alleen als elke controller hem gebruikt |
| Nog geen inloggen, rechten of spoor van wijzigingen | beide | In het portaal de kern |
