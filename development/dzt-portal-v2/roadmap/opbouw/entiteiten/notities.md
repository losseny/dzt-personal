# Entiteiten: notities en kennis

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `Note` | titel, tekst, prive of niet | `User`, `Customer`?, `Project`? | `notitie`, `dossier_item`, `gespreknotitie` |
| `NoteVersion` | een eerdere versie | `Note`, `User` | `notitie_versie` |
| `NoteQuestion` | een open vraag uit een notitie, met het antwoord | `Note`, `User`? | `notitie_vraag` |
| `Todo` | een eigen taak: tekst, deadline, klaar op | `User`, `Note`?, `MailThread`? | `eigen_todo`, `todo`, `notitie_todo` |
| `Meeting` | een meeting: begin, einde, met wie | `User`, `Customer`?, `Project`? | `wispr_meeting` |
| `MeetingReport` | het verslag en de stand | `Meeting`, `Document`? | `wispr_meeting.verslag` |
| `VoiceNote` | een ingesproken notitie of idee, voordat het een notitie is | `User`, `Note`? | `stem_notitie`, `idee_opname` |
| `KnowledgeArticle` | symptoom, oplossing, onderdeel, status | `User` | `kennis_item` |
| `KnowledgeArticleVersion` | een eerdere versie | `KnowledgeArticle`, `User` | `kennis_versie` |
| `KnowledgeQuestion` | een vraag aan de kennisbank, met antwoord en beoordeling | `User` | `kennis_vraag` |

- Een `Todo` is van een persoon. Werk voor een klant is een `Ticket` of een `ProjectTask`.
- De twee stromen `stem_notitie` en `idee_opname` worden een entiteit: beide zijn een opname die een notitie wordt.
- Bestanden en beelden bij een artikel zijn een `RemoteDocument`.
