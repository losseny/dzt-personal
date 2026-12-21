# Service: regels en grenzen

**Module:** [Service](service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de module altijd afdwingt of nooit doet, los van één functionaliteit. Elke regel `[gecontroleerd]` tenzij anders vermeld.

## Eén schrijver

- Tot de overstap schrijft Linear en leest Service; de schrijfroutes bestaan dan niet (404) (`werk/routes.mjs:120-125`, `werk/OVERSTAP.md:10-11`).
- Na de overstap schrijft alleen het portaal: de spiegel schrijft geen items meer (`werk/spiegel.mjs:340-344`) en het slot weigert elke mutation naar Linear, uit welke module ook (`werk/spiegel.mjs:30-36`, `server.mjs:1715-1716`).
- Eén schrijfpad voor een ticket: `wijzig()` voor het detail, de bulk, oppakken, sluiten en heropenen (`werk/routes.mjs:163-169`, `werk/routes.mjs:453`, `werk/routes.mjs:494`, `werk/routes.mjs:561`, `werk/routes.mjs:570`). Uitzonderingen die rechtstreeks schrijven: de stagepool (`werk/routes.mjs:467-468`, `werk/stagepool.mjs:47`), heropenen door de intake (`werk/support.mjs:245`), stil is dicht (`werk/storing.mjs:268-272`), het hernoemen van een label (`werk/routes.mjs:670`), de koppelingen van de spiegel (`werk/spiegel.mjs:213-217`), de ronde van de overdracht (`werk/overleg.mjs:104-110`) en het antwoord op een gevraagde update (`werk/overleg.mjs:213-214`).
- Een taak uit Linear (soort `taak`) is archief: nooit wijzigen, geen uren, geen timer (`werk/routes.mjs:132`, `werk/routes.mjs:772`, `werk/routes.mjs:786`).

## Sloten en gelijktijdigheid

- Elke wijziging van een item met `row_version`; verouderd geeft 409 (`werk/routes.mjs:133`). Labels en sjablonen ook (`werk/routes.mjs:663`, `werk/routes.mjs:760`). Een overdracht wijzigen ook (`werk/overleg.mjs:247`; stond tot 21 december 2026 bij Projecten).
- De regels van een overdracht worden nooit gewijzigd: de runtime mag in `werk_overdracht_regel` alleen lezen en toevoegen (`migraties/1168-service-los.sql:74`). Dit stond tot 21 december 2026 zonder vindplaats bij Projecten.
- Het item wordt vergrendeld met `FOR UPDATE` (`werk/routes.mjs:129`); de bulk vergrendelt op volgorde van id (`werk/routes.mjs:490-491`).
- Advisory locks: Leg uit met AI per ticket (`werk/routes.mjs:513`), Troubleshoot per persoon (`werk/troubleshoot.mjs:248`).
- Hooguit drie mutaties tegelijk op de server; de oorzaak werd gevonden met de toets van Service (`server.mjs:1115-1119`) `[gecontroleerd]` voor het commentaar; de grens zelf staat in `muteer` (module server).

## Idempotentie

- Hooguit één item per herkomst (`bron`, `bron_ref`) via de unieke index en `maakTicket` (`migraties/1020-werk.sql:64`, `werk/routes.mjs:95-98`).
- Elke supportmail één keer (`werk_mail_in`, `werk/support.mjs:209`); elke monitoringmelding één keer per herkomst (`werk/storing.mjs:149`); elke trap één keer per ticket (`werk/escalatie.mjs:152-154`); één push per inboxregel (`werk/push.mjs:35-36`); één ochtendbundel en één belletje voor de securitybot per dag (`werk/escalatie.mjs:136`, `werk/escalatie.mjs:191`).
- Sluiten van wat al dicht is en heropenen van wat al open is doen niets (`werk/routes.mjs:551`, `werk/routes.mjs:567`).
- Een terugkerend ticket één keer per sjabloon en periode (`werk/terugkerend.mjs:30-31`).
- Hooguit één open verzoek om een update per stuk werk (`migraties/1168-service-los.sql:27`, `werk/overleg.mjs:167-174`); per overdracht één lopende per collega en één regel per stuk werk: een tweede ronde draagt niets opnieuw over (`migraties/1168-service-los.sql:47`, `migraties/1168-service-los.sql:66`, `werk/overleg.mjs:99-102`). Blijft er werk zonder ontvanger, dan krijgt wie de overdracht maakte één inboxmelding met een vaste sleutel per overdracht (`werk/overleg.mjs:123-124`; stond tot 21 december 2026 bij Projecten).

## Audit

Acties die de module in `audit_event` schrijft: `werkitem.nieuw`, `werkitem.gewijzigd`, `werkitem.pool_erin`, `werkitem.pool_opgepakt`, `werkitem.uitleg`, `werkitem.opmerking`, `werkitem.portaalbericht`, `werkitem.contact`, `werkitem.label`, `werkitem.heropend`, `werkitem.antwoordconcept`, `werkitem.troubleshoot`, `werkitem.troubleshootartikel`, `werklabel.nieuw`, `werklabel.gewijzigd`, `werkterugkerend.nieuw`, `werkterugkerend.gewijzigd`, `uur.aangemaakt` (bron `werk`), `klus.ticket` (`werk/routes.mjs:243`, `werk/routes.mjs:471`, `werk/routes.mjs:534`, `werk/routes.mjs:559`, `werk/routes.mjs:586`, `werk/routes.mjs:612`, `werk/routes.mjs:635`, `werk/routes.mjs:656`, `werk/routes.mjs:671`, `werk/routes.mjs:676`, `werk/routes.mjs:753`, `werk/routes.mjs:765`, `werk/routes.mjs:779`, `werk/stagepool.mjs:50`, `werk/support.mjs:138`, `werk/support.mjs:247`, `werk/support.mjs:324`, `werk/terugkerend.mjs:41`, `werk/troubleshoot.mjs:258`, `werk/troubleshoot.mjs:282`, `klus/templates.mjs:101`). In de audit en het log alleen ids en codes, nooit een titel of tekst (`werk/spiegel.mjs:6`, `werk/support.mjs:16`, `werk/escalatie.mjs:16`).

Sinds 21 december 2026 horen daar ook bij: `werk.updatevraag`, `werk.updateantwoord`, `werkoverdracht.nieuw`, `werkoverdracht.gewijzigd`, `werkoverdracht.keuze` en `werk.overgedragen` (de laatste zonder actor) (`werk/overleg.mjs:176`, `werk/overleg.mjs:217`, `werk/overleg.mjs:240`, `werk/overleg.mjs:256`, `werk/overleg.mjs:270`, `werk/overleg.mjs:117`).

Zonder audit: stil is dicht (`werk/storing.mjs:268-276`), een ticket uit een storing of de brug (`werk/storing.mjs:247`, `werk/spiegel.mjs:316`), de spiegel en het zetten van de schakelaars van de triagezeef met `scripts/triage.mjs` (`scripts/triage.mjs:16`).

## Nooit naar de klant

- Een opmerking is intern, tenzij het team bewust een bericht voor Mijn DZT plaatst; er gaat geen mail of push naar de klant (`werk/routes.mjs:591-593`).
- Een foto is altijd intern (`werk/routes.mjs:601`).
- Een antwoord op supportmail wordt alleen een concept in Gmail; versturen doet een mens (`werk/support.mjs:13-14`).
- De escalatie stuurt nooit iets aan klanten en zet nooit een status of prioriteit (`werk/escalatie.mjs:9`).
- Troubleshoot en Leg uit met AI blijven intern (`werk/troubleshoot.mjs:4`, `werk/routes.mjs:507-509`).

## Privacy

- Naar een model gaat de klantnaam gemaskeerd; IP- en MAC-adressen, logins en wachtwoorden gaan nooit mee (`werk/uitleg.mjs:2-4`, `werk/troubleshoot.mjs:6-17`).
- Van een login toont het detail alleen dat hij er is, nooit het wachtwoord; een stagiair ziet het niet (`werk/routes.mjs:366`, `werk/routes.mjs:376`).
- Een mailgesprek op Stand van zaken alleen voor wie de mailbox mag zien; privé alleen de eigenaar (`werk/routes.mjs:46-64`).
- Supportmail komt nooit in DZT Mail: de Gmail-sync schrijft hem alleen in `support_bericht` (`migraties/1126-support-alleen-inname.sql:1-9`) `[alleen documentatie]` voor de sync zelf, die niet is gelezen.
- Een push en een escalatiemail noemen alleen de sleutel en de titel, geen klant (`werk/push.mjs:5`, `werk/escalatie.mjs:111-116`).
- Een stagiair ziet van andere items alleen sleutel en status (`werk/routes.mjs:337`); in de pool geen klantnaam of omschrijving (`werk/stagepool.mjs:28-30`).

## Geen AI, tenzij op een klik

Alles in deze module is een regel zonder model, behalve drie denk-taken op de klik van het team: Leg uit met AI (`werk/routes.mjs:506-509`), Troubleshoot en het concept voor een kennisartikel (`werk/troubleshoot.mjs:2-4`). Het model wordt nooit door de agent aangeroepen (`werk/routes.mjs:117`, `werk/troubleshoot.mjs:144`).
