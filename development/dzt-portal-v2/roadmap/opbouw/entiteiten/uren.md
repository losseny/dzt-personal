# Entiteiten: uren

> **Status:** besloten als eerste versie (Losseny, 22 december 2026: *"oke akkoord"*); opgesteld door Claude. Wat onder "Nog te bepalen" staat is nog open.

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 | Waarom apart |
|---|---|---|---|---|
| `TimeEntry` | wie, klant, project of ticket, eventueel de projecttaak, soort werk, datum, minuten, notitie, factureerbaar of niet | `Employee`, `Customer`, `Activity`, (`Project`), (`ProjectTask`), (`Ticket`) | `uur`, `werk_uur`, `projectstap_uur` | |
| `TimeEntryCorrection` | een correctie op een goedgekeurd uur: minuten erbij of eraf, met de reden | `TimeEntry`, `User` | `uur.correctie_van` | regel 1: v1 heeft er andere regels voor in dezelfde tabel; alleen een correctie mag negatief zijn |
| `Timesheet` | een week van een medewerker en de stand ervan | `Employee` | `uur_week` | regel 3 |
| `TimesheetReview` | elke keer indienen, terugsturen of goedkeuren, door wie en waarom | `Timesheet`, `User` | kolommen op `uur_week` | regel 4: v1 heeft per week één rij en bewaart dus alleen de laatste keer |
| `Timer` | de lopende timer van een medewerker | `Employee`, `Customer`, `Activity`, (`Project`), (`ProjectTask`), (`Ticket`) | `timer` | regel 3 |
| `Activity` | het soort werk, zoals installatie of reistijd | niets | `taak` | regel 4 |
| `ProjectActivity` | welk soort werk bij welk project mag | koppelt twee entiteiten | `project_taak` | koppeling; geen eigen module |
| `CostRate` | wat een medewerker per uur kost, vanaf een datum | `Employee` | `tarief`, soort `kost` | regel 1 |
| `SalesRate` | wat een project per uur betaalt, of een klant bij losse support, vanaf een datum | (`Project`), (`Customer`), (`Activity`) | `tarief`, soort `verkoop` | regel 1: hangt aan een project, een kosttarief aan een medewerker |
| `TimeSuggestion` | een voorstel uit de agenda, met het antwoord | `Employee`, (`TimeEntry`) | `uur_assistent` | regel 3 |

## Van wie en door wie

Het uur, de week, de timer, het kosttarief en het voorstel horen bij een `Employee` (zie [personeel.md](personeel.md)). Wie een week beoordeelt of een uur corrigeert is een `User`. In v1 schrijft een externe partner geen uren (`migraties/1139-partner.sql`), dus ieder die uren schrijft kan een `Employee` zijn, ook een stagiair of freelancer.

## Nog te bepalen

- **Uren zonder project.** Onderzocht in [uren-zonder-project.md](uren-zonder-project.md). Besloten (Losseny, 22 december 2026): een klant is verplicht, met daarbij een project of een ticket.
- **Vergrendeld.** In v1 een eigen kolom op `uur`. Voorstel: afleiden uit de week en de factuur, zodat het nooit kan tegenspreken.
- **Reistijd.** `uur.reis_van` hoort bij ritten en reiskosten; dat wordt daar uitgewerkt.
- **Tarief bij goedkeuren.** V1 zet het tarief van dat moment op het uur, zodat een later tarief niets verandert. Dat blijft.
