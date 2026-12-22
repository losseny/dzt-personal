# Overzicht: alle entiteiten en hun verwijzingen

> **Status:** besloten als eerste versie (Losseny, 22 december 2026: *"oke akkoord"*); opgesteld door Claude. Wat onder "Nog uit te werken" staat is nog open.

Een verwijzing tussen haakjes mag leeg zijn. `User` is het account en `Employee` de medewerker; die staan in [gebruikers.md](gebruikers.md) en [personeel.md](personeel.md).

## Klanten

| Entiteit | Verwijst naar |
|---|---|
| `Customer` | (`Customer`) |
| `CustomerBilling` | `Customer` |
| `CustomerLocation` | `Customer` |
| `Contact` | `Customer`, (`CustomerLocation`) |
| `CustomerDocument` | `Customer`, (`Project`) |
| `CustomerDocumentVersion` | `CustomerDocument`, `User` |
| `ServiceContract` | `Customer`, `CustomerLocation` |
| `CustomerSignal` | (`Customer`) |

## Projecten

| Entiteit | Verwijst naar |
|---|---|
| `Project` | `Customer`, (`CustomerLocation`), (`User`) |
| `ProjectBilling` | `Project` |
| `ProjectHold` | `Project` |
| `ProjectPhase` | `Project` |
| `ProjectTask` | `Project`, (`ProjectPhase`), (`User`) |
| `ProjectTaskComment` | `ProjectTask`, `User` |
| `ProjectTaskEscalation` | `ProjectTask`, `User` |
| `ProjectTaskWait` | `ProjectTask` |
| `ProjectTemplate` | niets |
| `ProjectLogEntry` | `Project`, (`ProjectTask`), (`Ticket`), (`CustomerDocument`), (`User`) |
| `ProjectNote` | `Project`, `User` |
| `ProjectSuggestion` | `Project`, (`ProjectPhase`), (`User`) |

## Uren

| Entiteit | Verwijst naar |
|---|---|
| `TimeEntry` | `Employee`, `Customer`, `Activity`, (`Project`), (`ProjectTask`), (`Ticket`) |
| `TimeEntryCorrection` | `TimeEntry`, `User` |
| `Timesheet` | `Employee` |
| `TimesheetReview` | `Timesheet`, `User` |
| `Timer` | `Employee`, `Customer`, `Activity`, (`Project`), (`ProjectTask`), (`Ticket`) |
| `Activity` | niets |
| `CostRate` | `Employee` |
| `SalesRate` | (`Project`), (`Customer`), (`Activity`) |
| `TimeSuggestion` | `Employee`, (`TimeEntry`) |

## Tickets

| Entiteit | Verwijst naar |
|---|---|
| `Ticket` | (`Customer`), (`CustomerLocation`), (`Project`), (`User`) |
| `TicketMessage` | `Ticket`, (`User`) |
| `TicketNote` | `Ticket`, `User` |
| `TicketEvent` | `Ticket`, (`User`) |
| `FollowUp` | `Ticket`, `User` |
| `TicketWait` | `Ticket` |
| `TicketEscalation` | `Ticket`, (`User`) |
| `PoolItem` | `Ticket`, `User` |
| `RecurringTicket` | (`Customer`), (`ServiceContract`), (`User`) |
| `Label` | niets |
| `DutyRoster` | `User` |
| `Device` | `CustomerLocation` |
| `DeviceAlert` | `Device`, (`Ticket`) |

## Gedeeld

| Entiteit | Verwijst naar |
|---|---|
| `Attachment` | niets |
| `Handover` | `User`, (`Project`), (`ProjectTask`), (`Ticket`) |
| `UpdateRequest` | `User`, (`ProjectTask`), (`Ticket`) |
| `ExternalReference` | niets |

## Koppeltabellen, zonder eigen module

`ProjectPartner`, `ProjectAlias`, `ProjectTaskRelation`, `ProjectActivity`, `TicketRelation` en `TicketLabel`.

## Regels die hieruit volgen

- Geen enkele entiteit verwijst via andere weer naar zichzelf. Alleen een klant kan naar een andere klant verwijzen (integrator, samengevoegd).
- Een uur of timer heeft minstens een project of een ticket.
- Een `SalesRate` geldt voor een project of voor een klant, niet voor allebei.
- `Timesheet` en `TimeEntry` horen bij elkaar via de medewerker en de week.
- Een ticket mag zonder klant bestaan, want in v1 komen die voor. Schrijf je er uren op, dan moet de klant bekend zijn.

## Nog uit te werken

- Hoe `Attachment` en `ExternalReference` aan verschillende entiteiten hangen.
- Gebruikers, facturen en de andere domeinen.
