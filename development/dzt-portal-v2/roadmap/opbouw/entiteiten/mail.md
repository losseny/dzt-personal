# Entiteiten: mail

> **Status:** voorstel van Claude, 22 december 2026; nog niet goedgekeurd

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

Het ophalen en versturen van mail is techniek en zit in `infrastructure`: de verbinding met Gmail, de sync, wachtrijen en herhaalde pogingen. In v1 zijn dat eigen tabellen (`gmail_*`, `outbox`, `operations`, `integration_operations`). Een mail die bewaard wordt en waar het team iets mee doet, is wel een entiteit.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `Mailbox` | adres, soort (persoonlijk of support), stand van de verbinding | `User`? | `mailboxes`, `gmail_connections` |
| `MailboxAccess` | wie een mailbox mag lezen of gebruiken | `Mailbox`, `User` | `mailbox_grants` |
| `MailThread` | een gesprek: onderwerp, laatste bericht | `Mailbox` | `mail_threads` |
| `MailMessage` | een bericht: van, aan, tekst, datum | `MailThread` | `mail_messages`, `support_bericht` |
| `MailThreadState` | hoe een gebruiker een gesprek heeft ingedeeld: bak, urgent, klaar, gepland | `MailThread`, `User` | `mail_bak`, `mail_board_routes` |
| `MailThreadLink` | bij welk project, ticket of welke klant een gesprek hoort | `MailThread`, `Project`?, `Ticket`?, `Customer`? | `mail_thread_projects`, `werk_mail`, `mail_koppelregel` |
| `MailDraft` | een concept: aan, onderwerp, tekst, door wie of door AI | `Mailbox`, `User`, `MailThread`? | `mail_drafts` |
| `MailDraftRevision` | een eerdere versie van een concept | `MailDraft` | `mail_draft_revisions` |
| `MailSignature` | een handtekening | `User`, `Mailbox`? | `mail_signatures` |
| `MailRule` | een vaste regel: van wie of waarover en in welke bak | `User`? | `mail_regel`, `mail_afzender_regels` |
| `MailAssessment` | het oordeel van AI: bak, urgent, vraag, reden | `MailThread` | `mail_weging`, `mail_filter`, `mail_samenvatting` |
| `MailAction` | wat er uit een mail volgt, voorgesteld of gedaan, met ongedaan maken | `MailThread` | `mail_actie`, `mail_werkitem`, `mail_projectvoorstel` |
| `MailReminder` | een gesprek waarin DZT op antwoord wacht | `MailThread`, `User` | `mail_wacht` |

- Welke berichten iemand heeft gelezen is een koppeltabel zonder eigen module.
- Supportmail staat in v1 in een aparte tabel. In v2 is het een `Mailbox` met eigen rechten en staat elke mail op een plek. Een `TicketMessage` verwijst dan naar de `MailMessage`.
- Daardoor zijn `Mailbox`, `MailThread` en `MailMessage` al nodig bij Service (milestone 4). De rest komt bij Mail (milestone 13).
