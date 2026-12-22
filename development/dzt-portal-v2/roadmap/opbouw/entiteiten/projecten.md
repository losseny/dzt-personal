# Entiteiten: projecten

> **Status:** besloten als eerste versie (Losseny, 22 december 2026: *"oke akkoord"*); opgesteld door Claude. Wat onder "Nog te bepalen" staat is nog open.

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

In v1 heeft `project` 24 kolommen en `projectstap` (de projecttaak) 39. Bij de taak gaat een groot deel over Notion en Linear; dat vervalt.

| Entiteit | Wat erin staat | Verwijst naar | In v1 | Waarom apart |
|---|---|---|---|---|
| `Project` | naam, code, soort, klant, locatie, leider, uitvoerder, streefdatum, uitvoerdatum, afgerond op | `Customer`, `CustomerLocation`, (`User`) | `project` | |
| `ProjectBilling` | facturatiemodel, reisbudget, prijs van een reisuur, opslag op reiskosten | `Project` | kolommen op `project` | regel 2: geldafspraken horen bij elkaar |
| `ProjectHold` | wanneer het project stil lag, waarom en tot wanneer | `Project` | `on_hold`, `on_hold_reden` | regel 3 en 4: eigen begin en einde |
| `ProjectAlias` | een andere naam waaraan een mail wordt herkend, zoals een werfnummer | koppelt twee entiteiten | `project.alias` | regel 4; geen eigen module |
| `ProjectPartner` | welke partner bij het project mag | koppelt twee entiteiten | `project_partner` | koppeling; geen eigen module |
| `ProjectPhase` | naam, doel, streefdatum, afgerond op | `Project` | `projectfase` | regel 4 |
| `ProjectTask` | nummer, titel, omschrijving, status (ook Review), prioriteit, deadline, eigenaar, fase, bespreken met de klant | `Project`, (`ProjectPhase`), (`User`) | `projectstap` | regel 4 |
| `ProjectTaskComment` | een opmerking bij een taak | `ProjectTask`, `User` | `projectstap_opmerking` | regel 4 |
| `ProjectTaskEscalation` | wie de taak wanneer heeft geescaleerd | `ProjectTask`, `User` | `geescaleerd_op`, `geescaleerd_door` | regel 4: v1 bewaart alleen de laatste keer |
| `ProjectTaskWait` | waarop de taak wacht, van wanneer tot wanneer | `ProjectTask` | `wacht_tekst` | regel 3 en 4: besloten door Losseny |
| `ProjectTaskRelation` | de ene taak hangt aan de andere | koppelt twee entiteiten | `projectstap_relatie` | koppeling; geen eigen module |
| `ProjectTemplate` | een vaste lijst fases en taken voor een nieuw project | niets | onderdeel van `kennis_item` | regel 1: een template is geen kennisartikel |
| `ProjectLogEntry` | update, besluit, risico, klantcontact, meerwerk | `Project`, (`ProjectTask`), (`Ticket`), (`Document`), (`User`) | `project_log` | regel 4 |
| `ProjectNote` | een notitie die tot taken kan leiden | `Project`, `User` | `projectnotitie` | regel 3: eigen status |
| `ProjectSuggestion` | een voorstel van AI of uit de agenda, met ja of nee | `Project`, (`ProjectPhase`), (`User`) | `projectvoorstel`, `project_auto` | regel 3: eigen status |

## Nog te bepalen

- **Template.** Een template bevat fases en taken. Hoe die regels worden opgeslagen is nog niet uitgewerkt.
- **Locatie.** Besloten (Losseny, 22 december 2026: *"akkoord"*): een project heeft altijd één locatie van de klant. Een taak krijgt geen eigen locatie, die volgt uit het project.
- `project_log` heeft een kolom `soort` met acht waarden. Of een besluit of risico meer nodig heeft dan een tekst en een datum is niet bekeken. Zo ja, dan wordt dat een eigen entiteit.
- Inkoop: `orderstatus` staat in v1 op zowel taak als ticket. Voorstel: die gaat naar de order bij Inkoop, die verwijst naar de taak of het ticket.
