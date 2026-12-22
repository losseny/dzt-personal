# Entiteiten: reizen en kosten

> **Status:** besloten (Losseny, 22 december 2026: *"oke is goed"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 | Waarom apart |
|---|---|---|---|---|
| `Ride` | een rit op een dag: van wie, waarheen, vervoer, kilometers, kosten, project | `Employee`, (`Project`), (`Trip`) | `rit` | |
| `Trip` | een reis van een of meer dagen: gepland of gemaakt, plaats, project, schatting | `Employee`, (`Project`) | `reis`, `reis_gepland` | samengevoegd: v1 heeft voor een geplande en een gemaakte reis twee losse tabellen |
| `TripBooking` | een hotel of vlucht bij een reis | `Trip` | `reis_boeking` | regel 4 |
| `Expense` | een bon: soort, bedrag, btw, waarmee betaald, project | `Employee`, (`Project`), (`Trip`), (`CardTransaction`) | `declaratie` | |
| `ExpenseReview` | elke keer dat een bon is goedgekeurd of afgewezen, door wie of door de vaste grens | `Expense`, (`User`) | `akkoord`, `akkoord_door`, `akkoord_op` | regel 4: na een wijziging wordt opnieuw beoordeeld |
| `ReimbursementBatch` | welke ritten en bonnen samen naar het salarisbureau of de boekhouding zijn gegaan | `User` | `rit_export`, `declaratie_bundel` | regel 3 |
| `MileageRate` | wat een medewerker per kilometer krijgt, vanaf een datum | `Employee` | `rit_tarief` | regel 4 |
| `MileageBillingRate` | wat een klant per kilometer betaalt, vanaf een datum | `Customer` | `rit_doorbelasting` | regel 4 |
| `DepartureAddress` | het vertrekadres van een medewerker | `Employee` | `gebruiker_vertrekadres` | privéadres, dus met eigen rechten |

- De foto of PDF van een bon is een `RemoteDocument`.
- De route en de kilometers komen van een externe dienst; dat zit in `infrastructure`.

## Nog te bepalen

- `plek` (vaste adressen) is deels niet meer nodig nu er `CustomerLocation` is. Voor adressen die geen klant zijn moet nog iets komen.
- `reis_plek` onthoudt bij welk project een plaats hoort. Of dat nog nodig is met locaties per klant is niet uitgezocht.
