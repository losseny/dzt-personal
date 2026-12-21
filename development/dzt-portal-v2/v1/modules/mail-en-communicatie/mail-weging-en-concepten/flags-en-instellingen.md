# Mail-weging-en-concepten: flags en instellingen

**Module:** [Mail-weging-en-concepten](mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `mail.weging` | De weegronde en het wachtoordeel | false | `migraties/113-mail-weging.sql:20`; `mail/weging.mjs:344`, `mail/wachten.mjs:62` |
| `mail.weging.live` | Het oordeel van de weging zet de bak | false | `migraties/113-mail-weging.sql:21`; `mail/weging.mjs:467` |
| `mail.afzender` | Het afzendergeheugen meten (schaduw) | true | `migraties/1577-mail-zuinig.sql:33`; `mail/weging.mjs:431` |
| `mail.afzender.live` | Het afzendergeheugen weegt zonder model | false | `migraties/1577-mail-zuinig.sql:34`; `mail/weging.mjs:437` |
| `mail.concepten` | De automatische conceptronde (voorstellen) | false | `migraties/114-mail-ai-concepten.sql:15-16`; `mail/concepten-ai.mjs:194` |
| `mail.concepten.schaduw` | De schaduwmeting met Haiku | false | `migraties/135-mail-concepten-stapel.sql:25-27`; `mail/concepten-ai.mjs:337` |
| `mail.samenvatting` | De samenvatting per mail | false | `migraties/1361-mail-samenvatting.sql:14`; `mail/samenvatting.mjs:78` |
| `mail.samenvatting.kort` | Kort bericht zonder model, bundelen, terugval | true | `migraties/1577-mail-zuinig.sql:8`; `mail/samenvatting.mjs:80` |
| `cc.push.stil` | De push bij een stille klantzaak (de taak geeft geen sleutels mee) | true | `migraties/130-mail-stil.sql:5-7`; `mail/stil.mjs:174`, `server.mjs:2044` |

De schakelaars worden gezet met `npm run mail -- aan|uit <naam>` (`scripts/mail.mjs:9-11`, `scripts/mail.mjs:174-175`).

## Beleid van de mailacties (`mail_actie_beleid`)

Per sleutel `uit`, `schaduw` of `aan`. Beginwaarden uit de gelezen migraties: `todo`, `sales`, `factuur`, `team`, `afwijzing`, `agenda`, `teamticket`, `factuurlabel` schaduw; `ter-info` uit (`migraties/118-mail-acties.sql:16-17`); `aanvraag`, `prijsaanvraag` schaduw (`migraties/123-mail-offerteaanvraag.sql:7`); `potlood` aan (`migraties/599-mail-potlood-beleid.sql:6`); `planblok` schaduw (`migraties/600-mail-planblok-beleid.sql:4`); `offertewijziging`, `offertetodo` schaduw (`migraties/606-offertewijziging.sql:11`); de offertewijziging doet alleen iets bij `aan` of `schaduw` (`mail/offertewijziging.mjs:61`, MLW-47 tot en met MLW-49, sinds 21 december 2026 in deze module); `order`, `orderlabel` schaduw (`migraties/1041-mail-regeltabel.sql:41`). De volledige lijst sleutels staat in `SLEUTELS` (`mail/acties.mjs:86`); de beginwaarden van de andere sleutels zijn hier niet nagezocht `[onbekend]`.

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Weging: gesprekken per aanroep, aanroepen per dag, dagen terug, tekens per bericht | 8, 100, 3, 2500 | `mail/weging.mjs:58` |
| Weging: reserve voor opnieuw wegen | 30 aanroepen | `mail/weging.mjs:61` |
| Vergeten mail: per dag, dagen terug | 10, 14 | `mail/weging.mjs:63` |
| Pauze na een modelfout (weging, samenvatting) | 30 minuten | `mail/weging.mjs:450`, `mail/samenvatting.mjs:131` |
| Afzendergeheugen: eerdere wegingen | 4 | `mail/weging.mjs:321` |
| Tijdslimiet en model van de CLI (standaard) | 4 minuten, haiku | `mail/weging.mjs:86` |
| Mailacties zonder klik per dag; wegingen per ronde | 10; 50 | `mail/acties.mjs:87`, `mail/acties.mjs:249` |
| Potlood: dagen vooruit | 365 | `mail/acties.mjs:74` |
| Dag uit een zin (agenda-item): dagen vooruit; vroegste uur voor een zeker anker | 60; 6 uur | `mail/cc-dagzin.js:113`, `mail/cc-dagzin.js:59` |
| AI-concepten per dag, dagen terug | 50, 7 | `mail/concepten-ai.mjs:22` |
| Afspraakmomenten: duur, marge, aantal | 60 min, 30 min, 3 | `mail/concepten-ai.mjs:28` |
| AI-concept: lengte | 20 tot 3000 tekens | `mail/concepten-ai.mjs:159` |
| Afsluittekst: lengte | 600 tekens | `mail/concepten-ai.mjs:433` |
| Modellen en tijden: conceptronde, op verzoek, herinnering, afsluiting, schaduw, Pas aan, samenvatting | Sonnet 5 min, Sonnet 90 s, Sonnet 90 s, Sonnet 3 min, Haiku 3 min, Sonnet 90 s, Haiku 3 min | `mail/concepten-ai.mjs:193`, `:373`, `:396`, `:479`, `:336`; `mail/stapel.mjs:222`; `mail/samenvatting.mjs:77` |
| Opdracht vastgelopen na | 2 uur | `mail/concept-opdracht.mjs:23` |
| Offertewijziging: vragen, model (MLW-48; verhuisd uit mail-naar-werk op 21 december 2026) | 8 vragen van 10 tot 300 tekens; `sonnet` drie minuten | `mail/offertewijziging.mjs:96`, `mail/offertewijziging.mjs:182` |
| Conceptmeting (`npm run concept-meting`): dagen terug | standaard 14, 1 tot en met 90 | `scripts/concept-meting.mjs:5` |
| Instructie bij AI-concept | 2000 tekens | `mail/routes.mjs:722` |
| Wens bij Pas aan; tekst bij Bewaar | 500; 20.000 tekens | `mail/stapel.mjs:224`, `mail/stapel.mjs:308` |
| Stapel: Gmail-concepten gelezen, per groepje, cache | 60, 6, 300 | `mail/stapel.mjs:136`, `mail/stapel.mjs:88` |
| Verstuur en Verwijder per dag | 40 | `mail/verstuur.mjs:35`, `mail/verwijder.mjs:34` |
| Herstelkopie: dagen, grootte | 30, 50.000.000 tekens | `mail/verwijder.mjs:35`, `mail/verwijder.mjs:38` |
| Tijdslimiet Gmail-aanroep Verstuur en Verwijder | 60 s | `mail/verstuur.mjs:48`, `mail/verwijder.mjs:47` |
| Bijlage in een concept | 5 MB | `mail/naar-gmail.mjs:23` |
| Concept: onderwerp, tekst, totaal | 1000, 500.000 tekens, 1.048.576 bytes | `mail/concepten.mjs:277-278` |
| Ontvangers per lijst | 100 | `mail/concepten.mjs:19` |
| Citaat in een concept | 20.000 tekens | `mail/concepten.mjs:78` |
| Je wacht op: dagen, opnieuw na, per aanroep, aanroepen per dag | 14, 2, 6, 6 | `mail/wachten.mjs:16` |
| Samenvatting: per dag, lengte, kort, per aanroep, wachten, per ronde | 300, 400, 400, 8, 10 min, 16 | `mail/samenvatting.mjs:22`, `mail/samenvatting.mjs:77` |
| Stille klantzaak: werkdagen, opnieuw na, push per dag, venster | 5, 5, 3, 60 dagen | `mail/stil.mjs:25` |

## Instellingen en geheimen

- De instelling `bedrijf` (bedrijfsnaam, KvK, btw, adres, IBAN, BIC) voor AI-concepten (`mail/concepten-ai.mjs:289-293`).
- De toestemming voor Verstuur en Verwijder: soort `verstuur` in `agenda.mjs`, geheim per gebruiker; naam uit het commentaar `google-verstuur-<id>` (`mail/verstuur.mjs:12-13`, `mail/verstuur.mjs:41`).
- De Gmail-koppeling voor concepten per persoon uit `gmail.mjs`; naam uit het commentaar `uren-google-gmail-<id>` (`mail/naar-gmail.mjs:2-3`, `mail/stapel.mjs:6`).
- De kluis voor de herstelkopie: de mail-sleutel van de Gmail-tokens (`mail/routes.mjs:147-148`, `mail/verwijder.mjs:66-67`).
- `CLAUDE_BIN` voor het pad van de CLI (`mail/weging.mjs:67`).
- Op het toestel: zie [offline en toestellen](offline-en-toestellen.md).
