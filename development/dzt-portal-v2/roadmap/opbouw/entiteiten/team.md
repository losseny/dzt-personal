# Entiteiten: team en beveiliging

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `Presence` | waar iemand op een dag is: kantoor, thuis, weg | `Employee` | `aanwezig_zelf`, `locatie_aanwezig` |
| `Feedback` | een melding of weekfeedback over het portaal, met het besluit | `User` | `feedback` |
| `Release` | een versie met wat er nieuw is |  | `release` |
| `SecurityAdvisory` | een openbaar lek in software, met de ernst |  | `advisory` |
| `SecurityFinding` | een klant met een apparaat dat geraakt wordt, met de stand | `SecurityAdvisory`, `Customer`, `Ticket`?, `Quote`? | `advisory_treffer` |
| `CareMoment` | een gepland moment uit een Care-contract | `ServiceContract`, `Ticket`? | `care_moment` |
| `CareReport` | het rapport per periode: concept, gecontroleerd, goedgekeurd | `ServiceContract`, `User`?, `Document`? | `care_rapport` |

- `CareMoment` en `CareReport` horen in de groep Klanten, naast `ServiceContract`.
- `SecurityAdvisory` en `SecurityFinding` horen in de groep Apparatuur. Welke apparaten geraakt zijn is een koppeltabel.
- Een profiel met functie, foto en telefoon hoort bij `Employee`. Welke release iemand heeft gezien is een koppeltabel.
