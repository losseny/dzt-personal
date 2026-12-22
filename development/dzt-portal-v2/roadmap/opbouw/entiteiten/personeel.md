# Entiteiten: personeel

> **Status:** besloten (Losseny, 22 december 2026: *"oke is goed"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 | Waarom apart |
|---|---|---|---|---|
| `Employee` | naam, functie, in dienst van en tot, het account als dat er is | (`User`) | `hr_medewerker` | een medewerker kan zonder account bestaan |
| `EmploymentContract` | soort dienstverband, uren per week en verlofrecht, vanaf een datum | `Employee` | `hr_medewerker.contract_min`, `verlofrecht_min`, `gebruiker.uren_week` | regel 4: iemand kan andere uren krijgen |
| `LeaveRequest` | vakantie of vrije uren, met de beslissing | `Employee`, (`User`) | `verlof`, soort `vakantie` en `vrij` | |
| `OvertimeRequest` | overwerk in een week, met de beslissing | `Employee`, (`User`) | `verlof`, soort `overwerk` | regel 1: levert uren op in plaats van dat het ze kost |
| `PayrollRun` | een maand die naar het salarisbureau gaat | (`User`) | `payroll_maand` | regel 3 |
| `PayrollStatement` | het overzicht van een medewerker in die maand | `PayrollRun`, `Employee` | `payroll_overzicht` | regel 4 |
| `EmployeeRecord` | een item in de HR-map: afspraak, gesprek, leerdoel, actie of document | `Employee`, `User` | `hr_item` | gevoelig, dus met eigen rechten |
| `Offboarding` | iemand die vertrekt, met de laatste werkdag | `Employee` | geen, v1 leest een Notion-pagina | regel 3 |
| `OffboardingTask` | wat er geregeld moet zijn, met deadline | `Offboarding`, (`User`) | geen, v1 leest een Notion-pagina | regel 4 |

- `Employee` is al nodig voor Uren en komt dus naar voren, van milestone 16 naar milestone 3. De rest van deze groep blijft later.
- Bij het inloggen komt het `employeeId` bij de gegevens van de gebruiker, zodat elke module "mijn uren" of "mijn verlof" kan vinden.
- Het saldo aan verlof en overwerk wordt uitgerekend, niet opgeslagen. Zo kan het nooit afwijken van de aanvragen.
- `EmployeeRecord` heeft een kolom `soort`, maar elke soort heeft dezelfde velden en regels. Splitsen helpt daar niet.
- Offboarding krijgt eigen entiteiten omdat de koppeling met Notion vervalt.
