# Entiteiten: leren

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `LearningProfile` | de route, start en begeleider van een stagiair | `User` (twee keer) | `learning.profiel` |
| `LearningGoal` | een doel voor een periode | `User` | `learning.doel` |
| `Lesson` | een les voor een persoon: titel, tekst, bronnen | `User` | `learning.stuk`, `personal_groei.leer_stuk` |
| `LessonAnswer` | wat iemand bij een les schreef | `Lesson` | `learning.antwoord`, `learning.stukvragen` |
| `LessonRepetition` | een herhaling van een les en de uitkomst | `Lesson` | `learning.herhaal`, `personal_groei.leer_herhaal` |
| `LessonQuestion` | een vraag over een les, met antwoord | `Lesson` | `learning.vraag`, `personal_groei.leer_vraag` |
| `AssignmentSubmission` | ingeleverd werk met de beoordeling | `User` (twee keer), `Lesson`? | `learning.inlevering`, `learning.extra` |
| `OnboardingItem` | een punt om af te vinken bij de start of de stage | `User` | `learning.week0`, `learning.onboarding`, `learning.stage` |
| `DailyTask` | wat iemand op een dag gaat doen | `User`, `Ticket`? | `learning.dagtaak` |
| `NewsItem` | nieuws voor het team | `User` | `learning.nieuws` |

- De lessen van Groei (prive) hebben bijna dezelfde kolommen als die van Learning. Daarom een `Lesson`, met zichtbaarheid per persoon.
