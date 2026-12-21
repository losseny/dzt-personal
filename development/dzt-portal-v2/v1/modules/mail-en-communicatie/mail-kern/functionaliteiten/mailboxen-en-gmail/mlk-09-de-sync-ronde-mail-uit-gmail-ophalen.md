# MLK-09 De sync-ronde: mail uit Gmail ophalen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak haalt nieuwe en gewijzigde mail op uit elke verbonden mailbox. De eerste keer is een volledige import van recente mail; daarna leest hij alleen de geschiedenis van Gmail (delta). Elk bericht wordt genormaliseerd (tekst, koppen, adressen, labels, HTML, bijlagen als metadata), krijgt een richting en komt in een gesprek. Wat niet te lezen is, gaat in quarantaine. Na de sync deelt dezelfde tik nieuwe gesprekken in met de vaste regels (MLK-25).
- **Stand in v1:** achter de flag `mail.gmail` (false, `migraties/105-mail-v1.sql:52`): de taak stopt met `uit` als de vlag uit staat en met `niet_ingericht` zonder OAuth-client of mailsleutel (`server.mjs:1846-1848`, `mail/gmail-dienst.mjs:39`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de server. Alleen mailboxen waarvan wie verbond nog editor is (`mail/gmail/index.mjs:280-284`).
- **Schermen:** geen scherm; de stand staat bij de mailbox (MLK-02).
- **Routes, functie of taak:** taak `mail-sync`, elke `15_000` ms (`server.mjs:1843-1856`); `syncRonde` (`mail/gmail-dienst.mjs:53-77`); `sync` (`mail/gmail/index.mjs:275-392`); `processMessage` (`mail/gmail/index.mjs:148-258`); `normalizeGmailMessage` (`mail/gmail/normalize.mjs:96-148`); `ingestMessage` (`mail/domain.mjs:189-220`); `listMessages`, `listHistory`, `getMessage`, `labelsVan` (`mail/gmail/client.mjs:96-105`, `mail/gmail/client.mjs:139-145`, `mail/gmail/client.mjs:166-167`).
- **Regels:**
  - Ritme: tussen 00:00 en 06:00 Amsterdamse tijd hooguit één keer per minuut (`server.mjs:1844-1845`). Per ronde hooguit 5 mailboxen, oudste eerst (`mail/gmail-dienst.mjs:53-55`); per mailbox hooguit 4 pagina's en 200 berichten (`mail/gmail-dienst.mjs:60`) en 25 000 ms (`mail/gmail/index.mjs:275`). Volgende poging: 5 s als er werk over is, 30 s als de mailbox bezet of los is, anders 15 s (`mail/gmail-dienst.mjs:62`). Na een fout: `Retry-After` of exponentieel tussen 30 s en 30 min met spreiding (`mail/gmail-dienst.mjs:44-47`); een fout die niet `retryable` is, wacht 60 minuten (`mail/gmail-dienst.mjs:70`).
  - Lease per mailbox van 60 s; twee rondes tegelijk doen geen dubbel werk (`mail/gmail/index.mjs:280-285`, `mail/gmail/index.mjs:130-141`).
  - Elke ronde ververst het token en leest het profiel; een ander adres geeft `gmail_account_mismatch` (`mail/gmail/index.mjs:290-294`). Bij de codes `gmail_reconnect_required`, `gmail_http_401`, `gmail_scope_mismatch` en `gmail_account_mismatch` gaat de verbinding op `reconnect_required` (`mail/gmail/index.mjs:387-388`).
  - De eerste import neemt de Inbox van de laatste `fullSyncDays` (60) dagen (`mail/gmail-dienst.mjs:28`, `mail/gmail/client.mjs:96-102`). Een verlopen history-id zet de mailbox terug op volledig (`mail/gmail/index.mjs:317-321`). Na een volledige ronde verliest wat niet meer gezien is het label `INBOX` (`mail/gmail/index.mjs:366-367`).
  - Een bekend bericht in delta haalt alleen de labels op; 404 betekent weg in Gmail (`mail/gmail/index.mjs:153-167`).
  - Een nieuw bericht dat niet in de Inbox of een gekozen folder staat en niet in een bekend gesprek, wordt overgeslagen; net als concepten, prullenbak en spam (`mail/gmail/index.mjs:218-225`).
  - Richting: `draft` bij het label DRAFT; `outbound` bij SENT of het eigen adres buiten de Inbox; anders `inbound` als er een afzender is (`mail/gmail/index.mjs:230`). Een emoji-reactie wordt `unknown` (`mail/gmail/index.mjs:234`, `mail/gmail/normalize.mjs:114`).
  - Alleen een nieuw inkomend bericht verhoogt `content_version` van het gesprek (`mail/domain.mjs:213-217`).
  - Bij de eerste import telt wat in Gmail al gelezen was als gelezen door wie verbond; daarna nooit meer (`mail/gmail/index.mjs:241-242`).
  - Normaliseren: platte tekst tot 100 000 tekens (`mail/gmail/normalize.mjs:123-135`); is de platte tekst kort of leeg, dan telt de tekst uit de HTML (`mail/gmail/normalize.mjs:136-139`); de HTML zelf wordt bewaard tot 524 288 tekens voor de weergave (`mail/gmail/normalize.mjs:115-118`); mojibake wordt hersteld (`mail/gmail/normalize.mjs:56-71`); bijlagen alleen als metadata, hooguit 20, zonder inline-plaatjes (`mail/gmail/normalize.mjs:72-91`). Een te groot bericht wordt opnieuw gehaald als alleen koppen (`mail/gmail/index.mjs:172-175`).
  - Quarantaine: een onleesbaar bericht of een bericht dat van gesprek wisselt (`mail/gmail/index.mjs:142-147`, `mail/gmail/index.mjs:208-213`).
  - Het Google-verkeer heeft een timeout van 15 000 ms, volgt geen redirect en leest begrensd (`mail/gmail/client.mjs:41-53`, `mail/gmail/client.mjs:29-39`); een fout draagt nooit URL, body of tekst van Google (`mail/gmail/client.mjs:72-75`).
  - In het log alleen codes en tellingen (`mail/gmail-dienst.mjs:65`, `mail/gmail-dienst.mjs:73`).
- **Gegevens:** schrijft `mail_threads`, `mail_messages`, `mail_read_receipts`, `gmail_sync_state`, `gmail_connections`, `gmail_quarantine`, `support_bericht`, `mail_regel_stand` (wissen); leest `mail_sync_labels`, `mailboxes`, `mailbox_grants`.
- **Toets:** `mail/toets.mjs:179` (eerste import), `mail/toets.mjs:231` (nieuw antwoord, eigen antwoord), `mail/toets.mjs:372` (`wachttijd`), `mail/toets.mjs:2974` (reismail met alles in de HTML).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Taak `mail-sync` | `server.mjs:1843` |
| `syncRonde`, `wachttijd`, `maakGmail` (dienst), `metTransactie` | `mail/gmail-dienst.mjs:53`, `mail/gmail-dienst.mjs:44`, `mail/gmail-dienst.mjs:28`, `mail/gmail-dienst.mjs:16` |
| `sync`, `processMessage`, `pageIds`, `fenced`, `quarantine` | `mail/gmail/index.mjs:275`, `mail/gmail/index.mjs:148`, `mail/gmail/index.mjs:259`, `mail/gmail/index.mjs:130`, `mail/gmail/index.mjs:142` |
| `normalizeGmailMessage`, `htmlToText`, `parseAddressList`, `herstelMojibake`, `bijlagenVan` | `mail/gmail/normalize.mjs:96`, `mail/gmail/normalize.mjs:41`, `mail/gmail/normalize.mjs:10`, `mail/gmail/normalize.mjs:62`, `mail/gmail/normalize.mjs:78` |
| `ingestMessage` | `mail/domain.mjs:189` |
| `createGoogleClient`, `request` | `mail/gmail/client.mjs:40`, `mail/gmail/client.mjs:43` |
