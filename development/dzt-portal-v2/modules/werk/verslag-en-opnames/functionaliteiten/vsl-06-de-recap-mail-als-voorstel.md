# VSL-06 De recap-mail als voorstel

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na het verslag zet het systeem een recap-mail aan de deelnemers klaar als voorstel in DZT Mail, met de samenvatting en de actiepunten in de mail zelf en zonder bijlage. Gmail wordt niet aangeroepen; de eigenaar zet het voorstel zelf in Gmail en verstuurt het zelf (`verslag/verslag.mjs:15-17`).
- **Stand in v1:** flag `verslag` (true), als deel van de verslagronde. `[gecontroleerd]`.
- **Wie:** het systeem op naam van de eigenaar, in zijn eigen mailbox.
- **Schermen:** geen eigen scherm; het voorstel staat bij de notitie en in DZT Mail (modules `notities` en `mail-weging-en-concepten`; `notities.mjs:118-120`).
- **Routes, functie of taak:** `kiesAfspraak` (`verslag/verslag.mjs:63-77`), `deelnemers` (`verslag/verslag.mjs:83-93`), `recapTekst` (`verslag/verslag.mjs:137-143`), `recapVoorstel` (`verslag/verslag.mjs:189-208`), binnen de taak `verslag`; de agenda via `leesAgenda` (`server.mjs:2340`).
- **Regels:**
  - De agenda van de dag van de meeting wordt gelezen als de meeting een begintijd heeft (`verslag/verslag.mjs:215-219`).
  - De afspraak: niet afgezegd, met begin- en eindtijd, niet privé of vertrouwelijk, niet als vrij getoond, geen blok uit Gmail, werklocatie, afwezig of focustijd, geen titel die `PRIVE` raakt, geen eigen mailactie, niet door de eigenaar afgeslagen en met minstens één andere genodigde die geen zaal is; minstens de helft van de opname valt erin. Bij gelijke overlap de kortste afspraak (`verslag/verslag.mjs:63-77`).
  - De ontvangers: organisator eerst, niet de eigenaar zelf, geen zaal, niet wie afzei, alleen geldige adressen, geen agenda-adressen, geen dubbele. Adressen op het eigen domein (`EIGEN_DOMEIN`) gaan in Cc, de rest in Aan; zijn er alleen collega's, dan gaan zij in Aan (`verslag/verslag.mjs:29`, `verslag/verslag.mjs:83-93`). Nooit van een model (`verslag/verslag.mjs:16-17`).
  - Onderwerp "Verslag <titel> (<datum>)" zonder regeleinden, hooguit 1000 tekens (`verslag/verslag.mjs:223`). De tekst: aanhef, samenvatting, actiepunten met wie, slotzin (`verslag/verslag.mjs:137-143`); de handtekening komt uit het profiel (`verslag/verslag.mjs:136`, `verslag/verslag.mjs:203`).
  - Eén voorstel per notitie: sleutel `<notitie_id>:verslag` in `notitie_mail`; bestaat die al, dan niets (`verslag/verslag.mjs:190-191`).
  - De mailbox: die van de eigenaar, waarvan het adres zijn e-mailadres is en waarop hij `editor` is (`verslag/verslag.mjs:192-193`).
  - Zonder ontvanger of zonder mailbox: alleen een rij in `notitie_mail` met de tekst en `fout` `geen_uitnodiging` of `geen_mailbox` (`verslag/verslag.mjs:194-197`).
  - Met mailbox: een concept via `maakConcepten` met een vaste sleutel per meeting; alleen bij revisie 1 wordt de tekst gezet; daarna `mail_drafts.bron = 'ai'` en `voorstel = 'notitie'` en een rij in `notitie_mail` met stand `voorstel` en het concept-id (`verslag/verslag.mjs:199-206`). Het concept-id gaat ook in `wispr_meeting.draft_id` (`verslag/verslag.mjs:224-225`).
- **Gegevens:** leest `app_users`, `mailbox_grants`, `mailboxes`, `notitie_mail`, `mail_drafts`; schrijft `notitie_mail`, `mail_drafts` (via DZT Mail en direct), `wispr_meeting`.
- **Toets:** `verslag/toets.mjs:27-58` (afspraak en deelnemers), `verslag/toets.mjs:160` (zonder uitnodiging geen voorstel), `verslag/toets.mjs:168` (de agenda hapert).
- **Zekerheid:** `[gecontroleerd]` voor deze module; wat `maakConcepten` en `bewaar` doen, is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kiesAfspraak`, `deelnemers` | `verslag/verslag.mjs:63`, `verslag/verslag.mjs:83` |
| `recapTekst`, `recapVoorstel` | `verslag/verslag.mjs:137`, `verslag/verslag.mjs:189` |
| `maakConcepten`, `metTransactie` | `verslag/verslag.mjs:24-25`, `verslag/verslag.mjs:199` |
