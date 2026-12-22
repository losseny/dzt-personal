# Entiteiten: assistent en regels

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `AssistantConversation` | een gesprek met de assistent | `User` | `kantoor_bericht.gesprek` |
| `AssistantMessage` | een vraag of antwoord, met beoordeling | `AssistantConversation` | `kantoor_bericht`, `vraag`, `vraagdzt_vraag` |
| `AssistantPermission` | wat een agent zelf mag, moet voorstellen of niet mag | `ServiceAccount` | `kantoor_recht`, `mail_actie_beleid` |
| `AssistantLesson` | iets wat de assistent moet onthouden | `User` | `kantoor_les`, `offerte_les` |
| `RuleHit` | iets wat een vaste regel vond en of het is opgelost |  | `regel_treffer` |
| `WorkChain` | een werkstroom van lead tot factuur, met stappen | `Customer`?, `Project`? | `crm_pagina` |
| `WorkChainStep` | een stap met status en deadline | `WorkChain`, `User`? | `crm_pagina` |
| `CodingSession` | een sessie van Claude op een werkplek | `User` | `ai_sessie` |

- De regels zelf staan in code. Alleen wat ze vinden staat in de database.

## Nog te bepalen

- De drie agents en wat ze mogen zijn nog niet uitgewerkt, zie [../../assistent.md](../../assistent.md). Deze groep kan daardoor nog veranderen.
- Hoe ketens zich verhouden tot `Order` en `Project`. Ze lijken elkaar te overlappen.
