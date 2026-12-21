# MLN-16 De planblokronde: werkblokken in de agenda

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor elke open zaak uit de mail (een open Doen-item, of een verse todo uit de mail) zet het systeem één getimed werkblok onder voorbehoud in een vrij gat van de werkdag, in de agenda van de eerste editor van de mailbox.
- **Stand in v1:** achter het beleid `planblok`, beginwaarde `schaduw` (`migraties/600-mail-planblok-beleid.sql:2-4`). In de schaduw wordt het slot gekozen en bewaard, maar niets in de agenda gezet (`mail/planblok.mjs:20`, `mail/planblok.mjs:425`). Met een andere stand dan `aan` of `schaduw` doet de ronde niets (`mail/planblok.mjs:311-312`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde. Zetten alleen met de eigen toestemming voor de agenda van die persoon (`potlood.gekoppeld`, `mail/planblok.mjs:350`).
- **Schermen:** geen eigen scherm; het blok staat in de Google-agenda. De werklijst toont de blokken en de dichte dagen (MLN-19, MLN-23).
- **Routes, functie of taak:** de taak `mail-planblok` met interval `15 * 60e3` (`server.mjs:1919-1923`); `planblokRonde` (`mail/planblok.mjs:310-434`); de vragen `VAN`, `ZAAK`, `KANDIDATEN`, `NOG_ZAAK` (`mail/planblok.mjs:177-220`); `schrijf` en `zet` binnen de ronde (`mail/planblok.mjs:318-335`).
- **Regels:**
  - Kandidaat: een Doen-item op `open` of `akkoord` dat niet stil is en niet als teamklus is doorgegeven; of een todo uit de mail (soort todo, sales of factuur, stand `gedaan`) van de laatste drie dagen, op een gesprek zonder Doen-item en niet na zijn Klaar (`mail/planblok.mjs:177-189`).
  - Verder: niet privé, niet spam, geen teamklus volgens de weging, niet klaar, niet door hem of zijn afzenderregel weggezet; nog met een inkomend bericht in de werk-Inbox; nog zonder werkblok, potlood of eigen planning op het gesprek; eerst urgent, dan oudste; hooguit 50 (`mail/planblok.mjs:200-219`). Een onderwerp dat privé lijkt valt weg (`mail/planblok.mjs:337`).
  - Bij `aan` worden eerst alle schaduwrijen gewist, zodat die zaken weer kandidaat zijn (`mail/planblok.mjs:315-316`).
  - Per persoon: zonder toestemming `geen_toestemming`; de agenda vers en volledig gelezen, anders `agenda_onbekend` (niet gelezen is nooit vrij) (`mail/planblok.mjs:349-352`, `mail/planblok.mjs:271-274`).
  - Een todo uit de mail wordt vlak voor het plannen vers gelezen; niet meer open of niet te lezen: niet plannen (`mail/planblok.mjs:226-229`, `mail/planblok.mjs:411-415`).
  - De rij in `mail_actie` heeft id `mailactie:planblok:<gesprek>`, één per zaak, ook na Ongedaan of verzetten (`mail/planblok.mjs:53`, `mail/planblok.mjs:416-421`). Titel `Werkblok: ` plus de titel of het onderwerp, hooguit 200 tekens (`mail/planblok.mjs:417`).
  - Zetten: vlak voor het zetten de rij opnieuw claimen; na het zetten teruglezen; kwam Ongedaan ertussen, dan het blok meteen weer weg (`mail/planblok.mjs:320-330`). Een fout: opnieuw, tot vijf pogingen of een duidelijk nee, dan `mislukt` (`mail/planblok.mjs:53`, `mail/planblok.mjs:331-334`).
  - Herkansing van een rij op `gepland`: alleen na een verse lezing, als de zaak nog open is en het slot nog vrij; anders wordt de rij gewist of `overgeslagen`; hooguit 20 per ronde (`mail/planblok.mjs:338-342`, `mail/planblok.mjs:371-395`).
  - Een blok dat voor 20 oktober 2026 via een todo werd ingepland, krijgt een rij `overgeslagen` met code `al_gepland` (`mail/planblok.mjs:397-407`).
  - De omschrijving zegt waarvoor, uit welke mail, hoe de duur tot stand kwam, dat verzetten mag en waar het weg kan (`mail/planblok.mjs:165-171`).
  - In het log alleen tellingen en codes (`server.mjs:1921`).
- **Gegevens:** schrijft `mail_actie`, `mail_planblok_dag`; leest `mail_actie_beleid`, `mail_werkitem`, `mail_threads`, `mailboxes`, `mailbox_grants`, `app_users`, `gebruiker`, `mail_messages`, `mail_weging`, `mail_bak`, `mail_afzender_regels`, `mail_bak_correcties`, `gebruiker_vertrekadres`; de todo via `notionTodo` (`server.mjs:1920`).
- **Toets:** `mail/toets.mjs:2305-2522` en `mail/toets.mjs:2599-2712` (de ronde, herkansing, Ongedaan, per dagsoort, teamklus).
- **Zekerheid:** `[gecontroleerd]`. `maakPotlood` (`agenda.mjs`) en `workInboxMessageSql` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `planblokRonde` | `mail/planblok.mjs:310` |
| `VAN`, `ZAAK`, `KANDIDATEN` | `mail/planblok.mjs:177`, `mail/planblok.mjs:200`, `mail/planblok.mjs:209` |
| De taak `mail-planblok` | `server.mjs:1919` |
