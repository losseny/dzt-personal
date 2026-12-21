# NOT-24 Mailvoorstellen uit een notitie

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** blijkt uit een notitie dat de eigenaar iemand moet mailen, dan schrijft het model een mail. De server zoekt het adres in de eigen mailgeschiedenis en zet de mail als voorstel in Concepten van DZT Mail; naar Gmail gaat hij pas op een klik van de eigenaar. Er wordt nooit verstuurd.
- **Stand in v1:** het voorstel in Concepten achter de vlag `notitie.mailvoorstel` (beginwaarde `false`, `migraties/1051-notitie-mailvoorstel.sql:4`; `notitie-dossier.mjs:192`). Zonder vlag blijft de mail een regel `notitie_mail` met stand `nieuw` bij de notitie (`notitie-dossier.mjs:182-183`).
- **Wie:** de dossierronde, voor notities van de eigenaar; de mailbox van de eigenaar met de rol `editor` (`notitie-dossier.mjs:206-207`).
- **Schermen:** Command, kaart "Mails om te sturen" met de stand, het adres of "adres niet gevonden, vul het zelf in", de reden en een link naar Concepten of Gmail (`notitieMailKaart`, `app.js:2462-2473`); portaal (`portaal/portaal.js:2318-2320`).
- **Routes, functie of taak:** binnen `verwerkInDossier` (`notitie-dossier.mjs:188-218`); `zoekAdres` (`notitie-dossier.mjs:106-119`), `soortOntvanger` (`notitie-dossier.mjs:122-127`), `verbodenVoor` (`notitie-dossier.mjs:130-137`), `maakConcepten` (`mail/concepten.mjs`, niet gelezen).
- **Regels:** hooguit `MAX_CONCEPTEN` (10) per dag in de stand `concept` of `voorstel` (`notitie-dossier.mjs:37`, `notitie-dossier.mjs:193-194`). Het adres komt uit berichten van de laatste drie jaar in de mailbox van de eigenaar waarvan naam of adres alle woorden van drie of meer letters bevat; alleen als er precies één adres overblijft, anders kiest de organisatie tussen meerdere; nooit een adres van het model; `noreply` en `mailer-daemon` vallen weg (`notitie-dossier.mjs:106-119`). Een mail aan een derde (niet het eigen domein, niet een domein dat op de klantnaam lijkt) die de klant of het project noemt, wordt `geweigerd` met `noemt_klant` (`notitie-dossier.mjs:122-127`, `notitie-dossier.mjs:200-202`). Zonder adres geen voorstel (`notitie-dossier.mjs:203`). Zonder mailbox `fout` met `geen_mailbox` (`notitie-dossier.mjs:208`). Het concept krijgt vaste sleutels `notitie-voorstel-<id>` en wordt gemarkeerd met `bron = 'ai'` en `voorstel = 'notitie'` (`notitie-dossier.mjs:209-214`). De stand op het scherm volgt het concept (`notities.mjs:117-120`). De prompt vraagt een mail aan een derde nooit de klant te noemen (`notitie-dossier.mjs:64`).
- **Gegevens:** leest `mail_messages`, `mailboxes`, `app_users`, `mailbox_grants`; schrijft `notitie_mail`, `mail_drafts`.
- **Toets:** `toets.mjs:2374` (kop noemt mailconcepten); `toets.mjs:2515` (twee mails bij de notitie).
- **Zekerheid:** `[gecontroleerd]`; `maakConcepten` en `metTransactie` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zoekAdres`, `soortOntvanger`, `verbodenVoor`, `MAX_CONCEPTEN` | `notitie-dossier.mjs:106`, `notitie-dossier.mjs:122`, `notitie-dossier.mjs:130`, `notitie-dossier.mjs:37` |
| `notitieMailKaart` | `app.js:2462` |
