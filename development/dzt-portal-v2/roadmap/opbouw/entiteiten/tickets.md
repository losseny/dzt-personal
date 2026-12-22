# Entiteiten: tickets

> **Status:** besloten als eerste versie (Losseny, 22 december 2026: *"oke akkoord"*); opgesteld door Claude. Wat onder "Nog te bepalen" staat is nog open.

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

In v1 zit dit in `werkitem`, met 44 kolommen. De kolom `soort` kent `ticket`, `taak` en `dev`. Er zitten dus drie dingen in één tabel.

| Entiteit | Wat erin staat | In v1 | Waarom apart |
|---|---|---|---|
| `Ticket` | nummer, titel, omschrijving, status, prioriteit, deadline, klant, project, eigenaar, bron, beoogde oplossing | `werkitem`, soort `ticket` | |
| `FollowUp` | de volgende stap, wanneer en of die gedaan is | `volgende_stap`, `opvolg_op` | regel 4: besloten door Losseny |
| `TicketWait` | waarop het ticket wacht, van wanneer tot wanneer | `wacht_op` | regel 3 en 4: besloten door Losseny |
| `PoolItem` | een ticket in de stagepool: wie zette het erin, niveau, wanneer klaar | zes kolommen `pool_*` | regel 2 en 3 |
| `TicketMessage` | contact met de klant: mail in, mail uit, bericht in het portaal | `werkbericht` | regel 4 |
| `TicketNote` | een notitie van een collega, nooit zichtbaar voor de klant | `werkbericht`, soort `notitie` | regel 1: zo kan een interne notitie niet per ongeluk naar de klant |
| `TicketEvent` | wat er is gewijzigd, door wie en wanneer | `werkbericht`, soort `gebeurtenis` | regel 1: maakt het systeem, niemand schrijft of wijzigt hem |
| `TicketRelation` | blokkeert, hoort bij, dubbel van | `werkrelatie` | koppeling; geen eigen module |
| `Label` | de lijst met labels | `werklabel` | regel 4 |
| `RecurringTicket` | een ticket dat op een vast ritme wordt gemaakt | `werk_terugkerend` | regel 3 |
| `TicketEscalation` | elke melding omdat niemand het ticket oppakt | `support_escalatie` | regel 4 |
| `DutyRoster` | wie er per week verantwoordelijk is en wie vervangt | `support_dienst` | regel 4 |
| `Device` | een apparaat uit de monitoring | `apparaat` | regel 4 |
| `DeviceAlert` | een melding van een apparaat | `apparaat_melding` | regel 4 |

De soort `dev` wordt een `ProjectTask` (besloten door Losseny, 22 december 2026). Op die dag stonden er 30 open dev-items in het portaal; bij geen ervan was de repo of de link ingevuld. Het Dev-bord blijft als scherm en toont de taken van softwareprojecten.

De soort `taak` komt niet terug: die kwam uit Linear. Bestaande taken gaan bij het overzetten naar `ProjectTask`.

## Een voorbeeld: supportmail wordt een ticket

1. `infrastructure/mail` haalt de mail op en zet een taak in de wachtrij.
2. De module `tickets` maakt het ticket.
3. De module `ticket-messages` bewaart de mail als eerste bericht.

## Nog te bepalen

- **Wachten.** `TicketWait` en `ProjectTaskWait` zijn twee entiteiten (voorstel Claude): zo verwijst elke rij naar precies één ding en blijven tickets en projecttaken los van elkaar.
- **Contact.** `werkbericht` heeft ook de soort `contact`. Of dat bij `TicketMessage` of `TicketNote` hoort is niet uitgezocht.
- **Moeilijkheid.** Die gebruikt v1 voor de punten van het seizoen. Voorstel: uitwerken bij Learning en seizoen.
- **AI bij een ticket.** `werk_uitleg` en `werk_troubleshoot` worden uitgewerkt bij de assistent.
