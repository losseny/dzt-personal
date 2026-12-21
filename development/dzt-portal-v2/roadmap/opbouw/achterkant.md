# Opbouw: de achterkant

> **Status:** om te werken: dit voorstel is voor C# geschreven; op 21 december 2026 is NestJS besloten. Wat blijft: lagen, een deel per module, de toets op de grens tussen modules, een vaste vorm voor achtergrondtaken, het spoor van wijzigingen en de API waaruit de voorkant haar aanroepen maakt
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [opbouw.md](opbouw.md), stap 5 van het plan van aanpak.

**Waarom dit bestand bestaat:** de achterkant is de ene kern onder de drie portalen ([../drie-portalen.md](../drie-portalen.md)). De
code template legt de opbouw ervan vast.

## Het voorstel

**Eén toepassing, in lagen, met per module een eigen deel.**

```
src/
  Domain/                 het domein: entiteiten, waardeobjecten, regels. Kent niets anders
    Gedeeld/              wat elke module gebruikt: geld in centen, tijd in minuten, de klok, de basis van een entiteit
    Uren/  Klanten/  ...  per module een map
  Application/            wat het systeem kan: per handeling een service
    Gedeeld/              rechten, de huidige gebruiker, fouten met een code
    Uren/  Klanten/  ...
  Infrastructure/         de database en de buitenwereld
    Persistence/          de context, per module de configuratie en de migraties
    Buiten/               mail, bestanden, de inlogdienst, het AI-model
  Presentation/           de API: per module de controllers
tests/
  Domain.UnitTests/  Application.UnitTests/  Api.Tests/  Architectuur.Tests/
```

| Keuze | Voorstel | Waar het vandaan komt |
|---|---|---|
| Lagen | De vier lagen van `dotnet-extreme` | [wat-losseny-al-bouwde.md](wat-losseny-al-bouwde.md) |
| Modules | Een map per module in elke laag, niet per module eigen projecten | 55 modules maal vier lagen zou ruim 200 projecten geven |
| Grens tussen modules | Een module gebruikt een andere alleen via de services van die module, nooit via haar tabellen of entiteiten. Een toets (`Architectuur.Tests`) bewaakt dat | Thema "Opbouw: grote bestanden en verweven modules" (72 knelpunten) |
| Een handeling | Een service met een interface en een repository, zoals in `dotnet-extreme` | Het nieuwste van de twee voorbeelden; minder lagen om te leren dan commands met MediatR, wat telt met een junior in het team |
| Domein | Entiteiten met private setters en waardeobjecten die zichzelf controleren, zoals in de voorbeelden | De regels over geld, uren en rechten staan dan op één plek |
| Achtergrondtaken | Een vaste vorm voor een taak, met de stand in de database | V1 heeft 86 taken; "Stand in het geheugen van het proces" is een thema met 39 knelpunten |
| Spoor van wijzigingen | Op één plek, bij het opslaan, voor elke module | Thema "Geschiedenis en audit" (33 knelpunten) |
| De API | Controllers per module, met een beschrijving van de API waaruit de voorkant haar aanroepen maakt | Voorkant en achterkant kunnen dan niet uit elkaar lopen |
| Toetsen | NUnit, zoals in de voorbeelden: het domein, de services en de API | |

## Twijfelgevallen

| # | Vraag | Wat Claude zou doen |
|---|---|---|
| 1 | Services met repositories (`dotnet-extreme`) of commands met MediatR (`PitaQueen-Backend-V3`)? | Services met repositories |
| 2 | In `dotnet-extreme` kent Application de laag DataInfrastructure (de interface van een repository staat bij de database). Zo houden, of omkeren zodat Application alleen het domein kent en de database de interface invult? | Omkeren: de regels zijn dan te toetsen zonder database. Het is wel anders dan je gewend bent |
| 3 | AutoMapper houden voor het omzetten naar een DTO? | Niet in de template: met de hand omzetten is meer typwerk maar je ziet wat er gebeurt. Geen sterke voorkeur |
| 4 | Eén toepassing met een deel per module, of grote domeinen (bijvoorbeeld Mail) apart? | Besloten op 21 december 2026 (*"akkoord"*): beginnen met één toepassing; splitsen als een domein te groot wordt |
