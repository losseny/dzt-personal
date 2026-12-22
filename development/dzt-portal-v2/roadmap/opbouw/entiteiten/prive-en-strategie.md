# Entiteiten: prive en strategie

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `WorkoutProgram` | een trainingsprogramma | `User` | `personal_fit.programs` |
| `WorkoutSession` | een training: gepland, gedaan, overgeslagen | `WorkoutProgram` | `personal_fit.sessions` |
| `FitnessCheckin` | energie, slaap en gewicht op een dag | `User` | `personal_fit.checkins` |
| `Renovation` | een verbouwing | `User` | `personal_verbouwing.woning` |
| `RenovationStep` | een stap | `Renovation` | `personal_verbouwing.stap` |
| `RenovationTask` | een taak met wie, datum en kosten | `RenovationStep` | `personal_verbouwing.taak` |
| `GrowthPhase` | een fase met een doel | `User` | `personal_groei.fase`, `personal_groei.roadmap` |
| `GrowthStep` | een doel, gewoonte of taak | `GrowthPhase` | `personal_groei.stap` |
| `GrowthReport` | een terugblik per week of maand | `User` | `personal_groei.rapport` |
| `Book` | een boek om uit te leren | `User` | `personal_groei.leer_boek` |
| `StrategyAdvisor` | een adviseur en zijn manier van kijken |  | `strategie_adviseur` |
| `StrategyDocument` | een document over de strategie |  | `strategie_document` |
| `StrategyDecision` | een vraag met het advies en het besluit | `Opportunity`?, `Customer`?, `Project`? | `strategie_vraag` |

- De prive-onderdelen krijgen een eigen groep `personal` en schema. Strategie is van het bedrijf en krijgt de groep `strategy`.
- Alles in `personal` is alleen zichtbaar voor de eigenaar van de rij.
- Het afvinken van een gewoonte per dag is een koppeltabel.
