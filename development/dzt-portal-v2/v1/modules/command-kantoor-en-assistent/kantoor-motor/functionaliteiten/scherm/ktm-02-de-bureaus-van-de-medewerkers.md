# KTM-02 De bureaus van de medewerkers

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke medewerker krijgt een bureau met meldingen uit de bronnen van het portaal: de secretaris de vragen uit DZT Mail, support de open tickets, de projectleider de ketens die rood of oranje staan, marketing de LinkedIn-leads, sales verstuurde offertes, offertedossiers, deals en stille klanten, de calculator concept-offertes, de boekhouder conceptfacturen en openstaande facturen. Chief ziet alles wat niet kan wachten; de Board de eerste vijf die voorgaan.
- **Stand in v1:** aan; geen eigen flag. Het bureau van sales leest deals alleen met `cc.opvolgen` aan (`kantoor/bronnen.mjs:97`). De uren ter goedkeuring worden niet meer gelezen: de bron is een vaste lege lijst (`kantoor/bronnen.mjs:317`). `[gecontroleerd]`
- **Wie:** de eigenaar; de bronnen worden gelezen met zijn rechten (`kantoor/bronnen.mjs:311-330`).
- **Schermen:** het scherm Kantoor, functie `bureau` (`app.js:10432-10450`); de kaart van Chief (KTM-03).
- **Routes, functie of taak:** onderdeel van `GET /api/kantoor` (`kantoor/routes.mjs:62-73`); `verzamel` (`kantoor/bronnen.mjs:311-372`); `bouwKantoor` (`kantoor/kern.mjs:267-378`).
- **Regels:** elke bron die niet te lezen is wordt `null` en staat als "niet gelezen" in beeld, nooit als leeg (`kantoor/bronnen.mjs:8`, `kantoor/kern.mjs:366-372`). Ernst `voor`, `daarna` of `wacht` komt uit vaste regels: een vraag zonder antwoord van een dag of ouder gaat voor, een vraag waarin de eigenaar alleen in Cc staat nooit (`kantoor/kern.mjs:274-287`); een ticket gaat voor bij een verstreken of vandaag vallende deadline of bij urgent (`kantoor/kern.mjs:288-296`); een offerte die 14 dagen of langer uit is heet `daarna` (`kantoor/kern.mjs:318-324`); een factuur met verstreken betaaltermijn `daarna` (`kantoor/kern.mjs:354-358`). Chief sorteert zwaarste eerst en daarbinnen langst wachtend (`kantoor/kern.mjs:243-249`, `kantoor/kern.mjs:360-363`). Wat de eigenaar liet rusten op Open (`open_rust`) of als ticket stil zette (`linear_stil`) gaat niet op een bureau (`kantoor/bronnen.mjs:253-269`). De rust geldt tot een datum en eindigt bij een nieuw bericht (`kantoor/bronnen.mjs:261`); een stil ticket blijft alleen weg binnen `RUST_DAGEN` en niet als het urgent is of de deadline vandaag of voorbij is (`kantoor/bronnen.mjs:266`). Een mailvraag die al als keten is opgepakt (`keten_mail`) gaat van het bureau van de secretaris (`kantoor/bronnen.mjs:321`, `kantoor/bronnen.mjs:334`). Mailvragen worden 30 s onthouden (`kantoor/bronnen.mjs:61-66`); tickets uit Linear 5 minuten (`kantoor/bronnen.mjs:28`, `kantoor/bronnen.mjs:39`). Na de overstap naar DZT Service (`werk.schrijver` aan) komen de tickets uit `werkitem` (`kantoor/bronnen.mjs:35-37`). Stille klanten: minstens 60 dagen geen contact, hooguit vijf (`kantoor/bronnen.mjs:91`, `kantoor/bronnen.mjs:108-114`).
- **Gegevens:** leest `kantoor_afgewezen`, `keten_mail`, `offerte_mail`, `factuur_mail`, `open_rust`, `linear_stil`, `mail_messages`, `mail_threads`, `mailboxes`, `mail_drafts`, `mail_weging`, `kantoor_lead`; via andere modules offertes, facturen, ketens en dossiers.
- **Toets:** `kantoor/toets.mjs:95`, `kantoor/toets.mjs:578`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verzamel`, `bouwKantoor`, `zonderRust`, `leesVragen`, `leesLinear`, `stilleKlanten`, `mailBijKetens` | `kantoor/bronnen.mjs:311`, `kantoor/kern.mjs:267`, `kantoor/bronnen.mjs:264`, `kantoor/bronnen.mjs:65`, `kantoor/bronnen.mjs:32`, `kantoor/bronnen.mjs:108`, `kantoor/bronnen.mjs:143` |
