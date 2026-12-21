# Mail-kern: regels en harde grenzen

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Toegang en sloten

- **Eerst het recht, dan de grant.** Elke vraag onder `/api/v1/` vraagt `mail.gebruiken` (`server.mjs:1608`). Daarna is elke mailbox, elk gesprek en elke telling beperkt tot mailboxen met een rij in `mailbox_grants` voor de actor; zonder grant is iets "niet gevonden" (404), ook voor tellingen (`mail/routes.mjs:6-7`, `mail/domain.mjs:27-34`, `mail/routes.mjs:888`).
- **Schrijven als `editor`.** Plannen, beoordelen, taken, project, ticket, Linear, werkitems, de sync aanvragen en Gmail-acties vragen de rol `editor` (`mail/domain.mjs:32`, `mail/mail-board.mjs:61`, `mail/werk.mjs:32`, `mail/werklijst.mjs:568`, `mail/routes.mjs:629`, `mail/routes.mjs:404`, `mail/routes.mjs:430`). Een bak kiezen, Klaar en uren boeken vragen alleen een grant (`mail/bakken.mjs:13-21`, `mail/werk.mjs:113`).
- **Verbinden en verbreken alleen door wie verbond** (`mail/gmail/index.mjs:25`).
- **De mail-actor komt nooit uit het verzoek.** Hij volgt uit de ingelogde gebruiker (`mail/routes.mjs:3-4`, `mail/routes.mjs:156-163`).
- **De eigenaar.** Projectmail, klantmail, projectvoorstellen, gelezen in Gmail, oude systeemconcepten, Verstuur en Verwijder zijn alleen voor het account `EIGENAAR` (`mail/routes.mjs:399`, `mail/routes.mjs:401`, `mail/routes.mjs:477`, `mail/routes.mjs:702`, `mail/routes.mjs:789-791`, `mail/routes.mjs:798`).
- **Het agent-account.** Vaste rechten `cc.eigenaar` en `mail.gebruiken`; alleen de paden in `AGENT_ROUTES` (`server.mjs:377-384`). Geen HTML van berichten, geen voorstel naar Gmail en nooit naar een adres dat het systeem nooit zag (`mail/routes.mjs:534`, `mail/routes.mjs:861-866`).
- **Op het portaal** staat van DZT Mail alleen `POST /api/v1/threads/:id/done` in `PORTAAL_PAD`; `/mail` staat niet in `PORTAAL_SCHIL` (`server.mjs:267-268`, `server.mjs:1189`).

## Wat de module nooit doet

- **Niet versturen.** Buiten de knop Verstuur in de conceptenstapel (`mail/verstuur.mjs`, andere module) verstuurt niets in DZT Mail (`mail/routes.mjs:8-9`, `gmail.mjs:6-9`). Er bestaat geen verzendaanroep in de supporttak (`mail/gmail/index.mjs:581-585`).
- **In Gmail alleen drie wijzigingen, elk achter een vlag en de bundel `archief`:** het label INBOX (Klaar), het label UNREAD eraf (gelezen) en het factuurlabel (`mail/gmail/client.mjs:113-131`). Altijd op bericht-id's, hooguit 100, met teruglezen; twijfel is `onbekend` zonder nieuwe poging (`mail/gmail/index.mjs:434-513`).
- **Geen label maken in Gmail.** Het factuurlabel moet precies één bestaand eigen label zijn (`mail/gmail/index.mjs:492-493`).
- **Een bak, de baan, Klaar zonder archief en een werkitem veranderen niets in Gmail** (`mail/bakken.mjs:6`, `mail/werklijst.mjs:458-459`).
- **De supportmailbox is nooit werk in DZT Mail.** Zijn berichten gaan naar `support_bericht`, niet naar `mail_threads` of `mail_messages` (`mail/gmail/index.mjs:185-204`, `migraties/1126-support-alleen-inname.sql:1-9`).
- **Een regel zet nooit Spam en gaat nooit over een keuze van de mens** (`mail/regels.mjs:9-10`, `mail/regeltabel.mjs:6-7`).

## Idempotentie en versies

- Schrijfacties met `once` vragen een `Idempotency-Key` van 16 tot 100 tekens; dezelfde sleutel met een ander verzoek geeft 409 `idempotency_conflict` (`mail/domain.mjs:39-52`, `mail/routes.mjs:415-419`).
- Klaar, beoordelen, taken, plannen, indelen en werkitems vragen de versie die de gebruiker zag; een andere geeft 409 (`mail/bakken.mjs:68`, `mail/domain.mjs:97`, `mail/mail-board.mjs:61-63`, `mail/werklijst.mjs:574`, `mail/werklijst.mjs:691`).
- Gelezen gaat alleen over de berichten in het leesbewijs (`mail/routes.mjs:375-387`).

## Audit

| Actie | Tabel | Vindplaats |
|---|---|---|
| `mailbox.registered`, `mailbox.support_registered` | `audit_events` | `mail/routes.mjs:592`, `mail/routes.mjs:579` |
| `gmail.connected`, `gmail.disconnect_requested`, `gmail.disconnected`, `gmail.folders_chosen` | `audit_events` | `mail/gmail/index.mjs:96`, `mail/gmail/index.mjs:114`, `mail/gmail/index.mjs:126`, `mail/gmail/index.mjs:425` |
| `thread.reviewed`, `thread.acknowledged`, `thread.linked`, `work_item.requested`, `work_item.done`, `work_item.reopened` | `audit_events` | `mail/domain.mjs:106`, `mail/domain.mjs:118`, `mail/domain.mjs:136`, `mail/domain.mjs:149`, `mail/domain.mjs:165`, `mail/domain.mjs:180` |
| `signature.gmail_sync` | `audit_events` | `gmail.mjs:78` |
| `mail.project_gekoppeld`, `mail.project_ontkoppeld`, `mail.ticket_gekoppeld`, `mail.linear_gekoppeld` (en ontkoppeld), `uur.aangemaakt` | `audit_event` | `mail/werk.mjs:104`, `mail/werk.mjs:158-159`, `mail/werk.mjs:118` |
| `mail.regel.maak`, `mail.regel.stand`, `mail.regel.volgorde`, `mail.regel.weg` | `audit_event` | `mail/regeltabel.mjs:118`, `mail/regeltabel.mjs:125`, `mail/regeltabel.mjs:137`, `mail/regeltabel.mjs:144` |
| `notitie.aangemaakt` (bron werklijst) | `audit_event` | `mail/werklijst.mjs:602` |

## Privacy en logs

- In het log alleen codes en tellingen, nooit inhoud of adressen (`mail/routes.mjs:127-129`, `mail/gmail-dienst.mjs:65`, `mail/gmail-dienst.mjs:73`, `server.mjs:1854`, `server.mjs:1885`).
- Een fout van Google draagt nooit URL, body of tekst van Google (`mail/gmail/client.mjs:72-75`).
- De koppeling voor Claude geeft nooit privé of niet gewogen gesprekken (`mail/routes.mjs:489-490`, `mail/routes.mjs:70-73`).
- Gevraagd aan jou neemt nooit een privé gewogen vraag (`mail/routes.mjs:253-254`).
- Bijlagen worden bij de sync nooit gedownload; alleen metadata zonder bestandsnaam (`mail/gmail/normalize.mjs:72-74`, `mail/gmail/normalize.mjs:112`).
- Tokens en de PKCE-verifier staan versleuteld (AES-256-GCM met context) (`mail/gmail/crypto.mjs:4-25`).
