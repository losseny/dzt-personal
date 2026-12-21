# MLK-12 De lijst: mappen, tellers, zoeken en meer laden

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van gesprekken in een map (Nieuw binnen, Gevraagd aan jou, Urgent, Todo, Ter info, Spam, Klaar, Alle mail en de drie bakken van het mailfilter), met per map een teller, zoeken op onderwerp of tekst en per 50 meer laden. Eén kaart per gesprek, op volgorde van het laatste inkomende bericht.
- **Stand in v1:** aan. In Command is de lijst het standaardscherm onder `#mail` zolang `mail.werklijst` uit staat (`app.js:3462`, `app.js:6167`); met de vlag aan staat hij onder `#mail/alle` (`app.js:3346`). De mappen Gevraagd aan mij, Meelezen en Reclame hangen voor de bak af van de vlag `mail.filter` (MLK-26). `[gecontroleerd]`.
- **Wie:** wie een grant heeft op de mailbox.
- **Schermen:** Command `#mail` of `#mail/alle` (`app.js:3457-3502`); het losse venster `/mail` (`mailclient/scherm.js:40-55`, `mailclient/mail.html:46-49`); de teller in het menu (MLK-46).
- **Routes, functie of taak:** `GET /api/v1/inbox?filter=&mailboxId=&q=&cursor=` (`mail/routes.mjs:693`); `inbox` (`mail/routes.mjs:230-286`); `KAART` en `kaart` (`mail/routes.mjs:180-228`).
- **Regels:** de filters staan in `MAPPEN` en `FILTERS` (`mail/routes.mjs:51-69`, `mail/routes.mjs:76`); een onbekend filter geeft 400 (`mail/routes.mjs:232`). Nieuw binnen is ongelezen Todo; Todo is gelezen Todo; beantwoorde gesprekken staan niet in Nieuw, Todo of Urgent (`mail/routes.mjs:54-56`). De bak van een gesprek volgt deze volgorde: de keuze van de gebruiker, zijn afzenderregel, een regel uit de regeltabel, het mailfilter met de vlag aan, anders Todo (`mail/routes.mjs:250`). Gevraagd aan jou neemt alleen een niet-privé vraag uit de weging van de huidige versie (`mail/routes.mjs:254`). Ongelezen is persoonlijk: een inkomend bericht zonder eigen leesbewijs, bij Gmail alleen met het label UNREAD (`mail/routes.mjs:184-187`, `mail/routes.mjs:259-262`). Alleen berichten in de Inbox, niet in spam of prullenbak, maken een kaart (`mail/mail-visibility.mjs:4-16`). Zoeken gebruikt dezelfde tekstindexen als Zoeken (`mail/routes.mjs:141-143`). Pagina's van 50 met een cursor op ontvangsttijd en id; de cursor hoort bij het filter (`mail/routes.mjs:46`, `mail/routes.mjs:236-242`, `mail/routes.mjs:285`). De tellers komen uit één aggregatie (`mail/routes.mjs:271-273`). De kaart bevat onder meer de samenvatting, de bak, Klaar, het oordeel van de AI van de huidige versie, de acties, de AI-opdracht en de gekoppelde taak (`mail/routes.mjs:212-228`). In Command kan een rij naar een map worden gesleept (`app.js:3475`, `app.js:3489-3494`).
- **Gegevens:** leest `mail_threads`, `mail_messages`, `mailbox_grants`, `mailboxes`, `mail_bak`, `mail_afzender_regels`, `mail_weging`, `mail_filter`, `mail_concept_opdracht`, `mail_drafts`, `mail_read_receipts`, `mail_board_routes`, `thread_work_links`, `work_items`, `mail_samenvatting`, `mail_actie`, `feature_flag`.
- **Toets:** `mail/toets.mjs:179`, `mail/toets.mjs:565` (bakken en Klaar), `mail/toets.mjs:708` (Gevraagd aan jou).
- **Zekerheid:** `[gecontroleerd]`. De keyset-cursor neemt geen momentopname; het commentaar zegt dat een kaart tussen pagina's kan verschuiven (`mail/routes.mjs:244-245`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `MAPPEN`, `FILTERS`, `ZOEK_LIJST`, `KAART`, `kaart`, `inbox` | `mail/routes.mjs:51`, `mail/routes.mjs:76`, `mail/routes.mjs:141`, `mail/routes.mjs:180`, `mail/routes.mjs:212`, `mail/routes.mjs:230` |
| `workInboxMessageSql` | `mail/mail-visibility.mjs:4` |
| `toonMail`, `gesprekKaart`, `MAPPEN` (scherm) | `app.js:3457`, `app.js:3364`, `app.js:3388` |
