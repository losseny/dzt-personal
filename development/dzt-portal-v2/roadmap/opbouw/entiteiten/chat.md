# Entiteiten: chat en contact

> **Status:** besloten (Losseny, 22 december 2026); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md) en [../../chat.md](../../chat.md).

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `ChatConversation` | een gesprek met een collega of een groep met een naam | | `chat_gesprek` |
| `ChatMember` | wie erin zit en tot waar gelezen | `ChatConversation`, `User` | `chat_lid` |
| `ChatMessage` | een bericht, ook als antwoord op een ander bericht | `ChatConversation`, `User`, `ChatMessage`? | `chat_bericht` |
| `ChatReaction` | een reactie op een bericht | `ChatMessage`, `User` | `chat_reactie` |
| `FocusStatus` | of iemand in focus is en tot wanneer | `User` | `teambord_modus` |
| `SharedMessage` | een bericht dat uit WhatsApp is gedeeld, met het voorstel voor een ticket | `User`, `Ticket`? | `deelbericht` |
| `PhoneCall` | welke klant er belde, zonder het nummer te bewaren | `Customer`, `Contact`? | `rinkel_gesprek` |

- **Geen bellen en geen scherm delen.** Losseny, 22 december 2026: *"akkoord maar we gaan geen call of screenshare functionaliteiten in bouwen en chat is iets waar we later nog in detail over gaan maar voor nu is het goed"*. `ScreenShare` (`scherm_sessie`) is daarom vervallen. De melding wie er belt blijft wel: *"die mag blijven"*. Dat is geen bellen vanuit het portaal.
- Bestanden in de chat zijn een `RemoteDocument`. Een @naam maakt een `Notification`.
- De sleutels van een telefoon die berichten deelt en van Rinkel zijn een `ServiceAccount`, zie [gebruikers.md](gebruikers.md).

## Nog te bepalen

- Losseny wil een chat op het niveau van Discord, voor alles rond berichten. Wat dat precies vraagt, zoals bewerken, vastzetten en zoeken, wordt later uitgewerkt.
