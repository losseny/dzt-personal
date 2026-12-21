# Vandaag en dag: gegevens

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `open_rust` | Rust tot een dag per zaak-id (`vraag:`, `keten:`, `todo:`), met de versie van het gesprek | `migraties/208-open-rust.sql:5-9` | `vandaag/open.mjs:499` (lezen), `vandaag/open.mjs:718`, `vandaag/open.mjs:732-734` (schrijven, wissen); ook kantoor ([inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md), regel 227) |
| `linear_stil` | Rust per ticket: soort `laat`, `herinnerd` of `toegewezen` en het tijdstip | `migraties/207-open.sql:4-7` | `vandaag/open.mjs:495-497`; ook kantoor |
| `open_kern` | De kern van een mail per gesprek en versie; tekst leeg = afgekeurd | `migraties/1230-open-kern.sql:4-10` | `server.mjs:621-623` |
| `denktank` | Voorgestelde denkvragen: soort, stand, code, aanleiding, inhoud, antwoord | `migraties/901-denktank.sql:4-13` | `dag/denktank.mjs:155`, `dag/denktank.mjs:186-187`, `dag/denktank.mjs:208`, `dag/denktank-cli.mjs:15` |
| `meeting_klaar` | Per meeting de gekozen documenten en wat mee moet | `migraties/1286-meeting-klaar.sql:5-11` | `dag/routes.mjs:654-655` (schrijven), `dag/routes.mjs:667` (lezen) |
| `push_dag` | Eén bundel per eigenaar, dag en soort, met de stand van de verzending | `migraties/501-meldingen.sql:4-13`, soorten uitgebreid in `migraties/511-bundels.sql:6-8` | `meldingen/bundel.mjs:203`, `meldingen/bundel.mjs:216`, `meldingen/bundel.mjs:223`, `meldingen/bundel.mjs:229`; ook fit; gelezen door `scripts/meldingen.mjs:39` |
| `push_urgent` | Per zaak en versie de stand van urgent (`gezien`, `nacht`, `bundel`, `bezig`, …) | `migraties/511-bundels.sql:11-17`, `migraties/512-bundels-nacht.sql:4-5` | `meldingen/bundel.mjs:191-192`, `meldingen/bundel.mjs:238`, `meldingen/bundel.mjs:265-279`; geteld door `scripts/meldingen.mjs:40-41` |
| `push_vertrek` | Per afspraak en begintijd het geplande en live vertrek, druk, file en stand | `migraties/513-push-vertrek.sql:8-22` | `meldingen/bundel.mjs:131-166`; geteld per stand door `scripts/meldingen.mjs:42` |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Gemaakt in | Wat de module ermee doet | Vindplaats |
|---|---|---|---|
| `push_toestel` | `117-push-vraag.sql` | lezen, `verlopen` en `laatst_ok` zetten; het script telt de toestellen zonder `verlopen` | `meldingen/bundel.mjs:100`, `meldingen/bundel.mjs:107-108`, `scripts/meldingen.mjs:38`, `scripts/meldingen.mjs:54` |
| `notitie`, `notitie_vraag` | `1004-notitie-dynamisch.sql` en eerder | voorbereidingsnotities maken (via `POST /api/notities`), vragen toevoegen, open vragen lezen | `dag/routes.mjs:49-50`, `dag/routes.mjs:600`, `dag/routes.mjs:628-650`, `vandaag/doorzet.mjs:64` |
| `kantoor_bericht` | eerder dan `207-open.sql` | eerdere keuzes van de eigenaar voor wie het doet; de check op `over` is verruimd | `vandaag/wie.mjs:253-254`, `migraties/207-open.sql:10-12` |
| `mail_threads`, `mail_messages`, `mailboxes`, `mailbox_grants`, `mail_weging`, `mail_bak`, `mail_drafts`, `mail_actie`, `mail_verstuurd`, `mail_thread_linear`, `mail_planblok_dag`, `mail_actie_beleid` | migraties van mail | alleen lezen | `vandaag/context.mjs:144-148`, `vandaag/wie.mjs:293-309`, `vandaag/open.mjs:507-513`, `vandaag/overzicht.mjs:235-261`, `dag/routes.mjs:104-139`, `dag/routes.mjs:878-920`, `meldingen/bundel.mjs:210-211` |
| `audit_event` | platform | lezen (`todo.klaar`, `keten.afgevinkt`, `doorzet.ticket`) en schrijven via `audit` | `vandaag/open.mjs:512`, `vandaag/overzicht.mjs:259-260` |
| `klant`, `gebruiker`, `uur`, `project`, `offerte`, `rit`, `instelling`, `externe_bron`, `app_users`, `feature_flag` | diverse | lezen; `feature_flag` ook zetten door de CLI en door `scripts/meldingen.mjs` (rol `eigenaar`) | `scripts/meldingen.mjs:25`, `scripts/meldingen.mjs:29`, `scripts/meldingen.mjs:58-59`, `vandaag/wie.mjs:247-251`, `dag/routes.mjs:298`, `dag/routes.mjs:387`, `dag/routes.mjs:468`, `dag/routes.mjs:878-879`, `dag/voorbereiding.mjs:64`, `dag/voorbereiding.mjs:238`, `dag/denktank-cli.mjs:10` |
| `projectstap`, `werkitem` | werk | `row_version` lezen voor Klaar | `vandaag/takenlijst.mjs:71`, `vandaag/takenlijst.mjs:75` |

## Buiten de database

- De to-do-lijst via de functie `notion` (`TODO_BRON`, `vandaag/todo.mjs:15`, `server.mjs:1721`); welke opslag erachter zit, is `[onbekend]`.
- De map `DZT_KLAARGEZET` met PDF's (`klaargezet.mjs:12`).
- Google-tokens in de geheimenopslag (`agenda.mjs:5-6`, `agenda.mjs:35-40`).
- De VAPID-sleutel `uren-vapid` in de geheimenopslag; het script leest alleen of hij er is (`scripts/meldingen.mjs:43`).
- Veel staat alleen in het geheugen van het proces: de lijst Open, kernen, de feiten van wie het doet, de geheugens per bron in `dag/`, de Routes-teller, het laatste vertrek, de meetingkeuzes en de laatste voorbereidingscheck (zie [regels-en-grenzen](regels-en-grenzen.md)).

## Eenheden en vaste afspraken

- Dagen als `JJJJ-MM-DD` in Amsterdamse tijd (`agenda.mjs:271`, `vandaag/open.mjs:57`).
- Werkdagen: maandag tot en met vrijdag zonder Nederlandse feestdagen (`vandaag/open.mjs:27-28`).
- Rijtijd en file in minuten; tijden als ISO-tekst (`dag/routes.mjs:1010`, `dag/routes.mjs:1073`).
- Bedragen in centen als `BigInt` in de factuurrijen (`vandaag/open.mjs:381`).
