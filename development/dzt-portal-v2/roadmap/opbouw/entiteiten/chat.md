# Entiteiten: chat en contact

> **Status:** voorstel van Claude, 22 december 2026; nog niet goedgekeurd

**Hoort bij:** [entiteiten.md](entiteiten.md) en [../../chat.md](../../chat.md).

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `ChatConversation` | een gesprek met een collega of een groep met een naam | | `chat_gesprek` |
| `ChatMember` | wie erin zit en tot waar gelezen | `ChatConversation`, `User` | `chat_lid` |
| `ChatMessage` | een bericht, ook als antwoord op een ander bericht | `ChatConversation`, `User`, `ChatMessage`? | `chat_bericht` |
| `ChatReaction` | een reactie op een bericht | `ChatMessage`, `User` | `chat_reactie` |
| `ScreenShare` | wie zijn scherm deelde, met wie en wanneer | `ChatConversation`, `User` | `scherm_sessie` |
| `FocusStatus` | of iemand in focus is en tot wanneer | `User` | `teambord_modus` |
| `SharedMessage` | een bericht dat uit WhatsApp is gedeeld, met het voorstel voor een ticket | `User`, `Ticket`? | `deelbericht` |
| `PhoneCall` | wie er belde en bij welke klant dat hoort | `Customer`?, `Contact`? | `rinkel_gesprek` |

- Bestanden in de chat zijn een `Attachment`. Een @naam maakt een `Notification`.
- De sleutels van een telefoon of van Rinkel zijn een `ServiceAccount`, zie [gebruikers.md](gebruikers.md).

## Nog te bepalen

- Losseny wil een chat op het niveau van Discord, voor alles rond berichten. Wat dat precies vraagt, zoals bewerken, vastzetten en zoeken, wordt later uitgewerkt.
