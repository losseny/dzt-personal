# Het databaseschema: afspraken voor de tabellen

> **Status:** afspraken uit de gesprekken met Losseny en uit de code van `dzt-portal-v2`, 22 december 2026. Wat een voorstel is staat erbij.

**Hoort bij:** [entiteiten.md](entiteiten.md) en [overzicht.md](overzicht.md).

Het schema staat voor nu alleen hier. De tabellen komen in code zodra een milestone ze nodig heeft (Losseny, 22 december 2026).

## Indeling

- Een groep is een map in de code en een schema in PostgreSQL. `Contact` staat dus in `customers.contact`.
- Elke entiteit is een tabel met een module. Modules staan naast elkaar in hun groep.
- Namen in de code en de database zijn Engels. De entiteit is enkelvoud (`Contact`), de module meervoud (`contacts`).

## Wat elke tabel heeft

| Kolom | Betekenis |
|---|---|
| `id` | een uuid, zodat niemand het volgende nummer kan raden |
| `createdAt`, `updatedAt` | wanneer de rij is gemaakt en gewijzigd |
| `deletedAt` | gevuld als de rij is verwijderd; hij blijft in de tabel |

Een zichtbaar nummer, zoals een ticketnummer of factuurnummer, is een eigen kolom naast `id`.

## Verwijzingen

- Binnen een module mag een entiteit rechtstreeks naar een andere verwijzen.
- Naar een andere module bewaar je alleen het id, zoals `customerId`. De gegevens vraag je aan de service van die module.
- De database bewaakt ook die verwijzing met een foreign key. Die staat alleen in de migratie, want de code van de modules blijft gescheiden. Nog te bouwen bij de eerste tabel die naar een andere module verwijst: zorgen dat TypeORM de foreign key niet weghaalt als het zelf een migratie maakt.
- Verwijzingen lopen een kant op. Er zijn geen kringen.
- Een koppeltabel heeft geen eigen module en hoort bij de entiteit die hem beheert.

## Vaste afspraken

| Onderwerp | Afspraak |
|---|---|
| Geld | hele centen |
| Tijdsduur | hele minuten |
| Tarieven en contracten | een rij per ingangsdatum, zodat oude bedragen blijven kloppen |
| Iets met een begin en einde | een eigen entiteit, zoals `ProjectHold` en `TicketWait` |
| Uitgegeven of akkoord | daarna onveranderlijk: `InvoiceDocument`, `QuoteVersion`, `DeliveryApproval` |
| Een voorstel van AI | een eigen entiteit met ja of nee, los van wat een mens heeft gekozen |
| Totalen en saldo's | uitgerekend, niet opgeslagen |
| Wie heeft iets gewijzigd | de audit legt vast wie, wat en wanneer; welke velden, niet de oude waarden |
| Oude nummers uit andere systemen | `ExternalReference` |
| Bestanden | `RemoteDocument`, zie [bestanden.md](bestanden.md) |

## Nog te bepalen

- ~~**Bewaakt de database verwijzingen tussen modules?**~~ Besloten door Losseny op 22 december 2026: ja (*"ik ben het hier mee eens, maar ik wil nu even geen fields toevoegen da doe ik later"*). Zie Verwijzingen.
- De exacte velden, per milestone.
