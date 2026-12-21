# Regels en ketens: regels en grenzen

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module altijd afdwingt

- **Geen AI.** De regelmotor is deterministisch en roept nooit een model aan (`regels/kern.mjs:3-4`); de keten-rondes zijn soort `regel` (`achtergrond.mjs:41`, `achtergrond.mjs:44`). De concepttekst van Plan dit is een vaste vorm (`ketens/plan.mjs:26-32`).
- **Een regel doet alleen een voorstel of een melding.** Andere acties bestaan niet (`regels/kern.mjs:11`, `regels/kern.mjs:160`, `regels/kern.mjs:179`). Een melding alleen bij een trigger zonder klantnaam in de titel (`regels/kern.mjs:180`).
- **Alleen zakelijk.** Elke lees- en schrijfactie op ketens weigert of laat een keten met een ander domein dan `DZT` weg (`ketens/kern.mjs:78`, `ketens/schrijf.mjs:29`, `ketens/schrijf.mjs:105`, `ketens/schrijf.mjs:154`, `ketens/schrijf.mjs:168`, `ketens/schrijf.mjs:217`, `ketens/plan.mjs:61`, `ketens/mailsync.mjs:82`). Pak op weigert een privégesprek (`ketens/routes.mjs:91`); `sluitTodos` laat privé en gevoelige todo's staan (`ketens/mailsync.mjs:29`).
- **Vers lezen, schrijven, teruglezen.** Elke schrijfactie op ketens leest eerst zonder geheugen en keurt; na het schrijven leest ze terug; wijkt het af, dan 502 (`ketens/schrijf.mjs:51-52`, `ketens/schrijf.mjs:83-86`, `ketens/schrijf.mjs:143-144`, `ketens/schrijf.mjs:181`, `ketens/schrijf.mjs:253-254`).
- **Alleen status- en datumvelden bij afvinken en de rondes.** Nooit titels, notities of verwijderen (`ketens/schrijf.mjs:5-7`, `ketens/mailsync.mjs:11`). Weghalen bestaat ook in PostgreSQL niet (`ketens/ketens-db.mjs:8`).
- **Nooit vanzelf Klaar.** De rondes zetten hooguit Te bevestigen of Huidige stap (`ketens/mailsync.mjs:9`, `ketens/mailsync.mjs:133`, `ketens/mailsync.mjs:224`, `ketens/mailsync.mjs:249`); afronden alleen op een klik (`ketens/schrijf.mjs:198`).
- **Nooit versturen.** Plan dit zet alleen een concept klaar (`ketens/routes.mjs:143-144`, `ketens/routes.mjs:161`); in de agenda gebeurt niets (`ketens/plan.mjs:3-4`).
- **Onbekend telt nooit als vrij.** Een concept alleen als elke onbekende agenda door de eigenaar is bevestigd (`ketens/plan.mjs:70-72`).
- **Gegevens uit de database, niet uit het verzoek.** Pak op neemt onderwerp, thread en taak uit de database (`ketens/routes.mjs:81-82`); Plan dit rekent het voorstel op de server opnieuw (`ketens/routes.mjs:143`, `ketens/routes.mjs:148`).
- **Schaduw eerst.** De rondes wacht en volgende schrijven met de flag uit niets en leggen per stap per dag één audit vast (`ketens/mailsync.mjs:144-146`, `ketens/mailsync.mjs:200-204`). Een regel kan in de schaduw staan (`regels/routes.mjs:7`, `regels/routes.mjs:73`).
- **Een kapotte definitie sluit niets.** Met fouten in `regels/werkstromen.json` sluit de ronde geen treffers van verdwenen regels (`regels/routes.mjs:88-90`).
- **Een niet gelezen bron opent of sluit niets** (`regels/routes.mjs:72`, `regels/kern.mjs:24`).
- **Grenzen per ronde:** hooguit vijf stappen per ronde en vijf todo's per Klaar (`ketens/mailsync.mjs:21`).
- **De link van een signaal** is een `#`-adres of een adres op het eigen portaal, afgedwongen in de database (`migraties/1640-regel-link-https.sql:6-7`).

## Idempotentie

- Een treffer is uniek per regel en sleutel; dezelfde treffer opent niet twee keer (`migraties/1042-regels.sql:18`, `regels/routes.mjs:75-76`).
- Plan dit gebruikt een vaste sleutel per inhoud voor het concept (`ketens/routes.mjs:156-157`).
- Een nieuwe stap met een naam die al open staat wordt niet nog eens gemaakt (`ketens/schrijf.mjs:220-222`).
- Pak op: een gesprek dat al in `keten_mail` staat geeft 409 (`ketens/routes.mjs:89`); `thread_id` is de sleutel (`migraties/302-keten-mail.sql:5`).
- De schermen sturen een `sleutel` mee met elk POST-verzoek (`app.js:7811`, `app.js:8443`); wat de server daarmee doet hoort bij de module Server.

## Audit-acties

| Actie | Object | Waar |
|---|---|---|
| `regel.weg` | `regel_treffer` | `regels/routes.mjs:121` |
| `keten.opgepakt` | `mail_thread` | `ketens/routes.mjs:95` |
| `keten.maak_huidig`, `keten.afgerond`, `keten.plan_concept`, `keten.afgevinkt` | `keten` | `ketens/routes.mjs:135`, `ketens/routes.mjs:140`, `ketens/routes.mjs:160`, `ketens/routes.mjs:166` |
| `keten.beantwoord`, `keten.beantwoord_onbekend` | `keten_stap` | `ketens/mailsync.mjs:136` |
| `keten.wacht`, `keten.wacht_onbekend`, `keten.wacht_schaduw` | `keten_stap` | `ketens/mailsync.mjs:227`, `ketens/mailsync.mjs:215` |
| `keten.volgende`, `keten.volgende_onbekend`, `keten.volgende_schaduw` | `keten_stap` | `ketens/mailsync.mjs:249-250`, `ketens/mailsync.mjs:240` |
| `todo.klaar`, `todo.klaar_onbekend`, `todo.wacht`, `todo.wacht_onbekend`, `todo.offerte_open` | `notion_todo` | `ketens/mailsync.mjs:60`, `ketens/mailsync.mjs:63`, `ketens/mailsync.mjs:69` |

In de audit en het log alleen id's en codes (`regels/routes.mjs:8`, `ketens/mailsync.mjs:11`). De rondes schrijven de audit zonder gebruiker (`{ id: null }`, `ketens/mailsync.mjs:136`).

## Privacy

- De agent krijgt de signalen niet (`vandaag/open.mjs:679-685`) en heeft geen toegang tot `/api/regels` (`regels/routes.mjs:101`).
- Een trigger met een klantnaam in de titel mag geen melding geven, omdat de titel op het vergrendelscherm komt (`regels/kern.mjs:9-10`, `regels/kern.mjs:180`).
- In de bestanden staan namen hard: `regels/werkstromen.json:25`, `regels/werkstromen.json:53`, `regels/kern.mjs:150`, `ketens/plan.mjs:9-10`, `ketens/schrijf.mjs:140`, `ketens/schrijf.mjs:247`, `app.js:4197` (namen niet overgenomen).
