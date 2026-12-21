# Module: Inkoop

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Inkoop houdt een lijst bij van inkoopfacturen die binnenkomen in de mail van de eigenaar. De bron is het Gmail-label
`Administratie/- Niet betaalde Facturen`: label aan is open, label weg is betaald (`inkoop/inkoop.mjs:99-111`). Een regel zonder AI
leest daarna de factuurvelden uit de PDF (`inkoop/pdf.mjs:1-4`). De eigenaar vult aan, bevestigt het IBAN per leverancier, zet de
status op Gecontroleerd of Betaald, maakt een SEPA-betaalbestand (pain.001) dat hij zelf in de bank uploadt en kiest een project per
factuur. Een betaalde factuur gaat, met de schakelaar aan, vanzelf naar het inkoopadres van Exact en verhuist in Gmail naar het label
`Administratie/- Doorgestuurd (en betaald)` (`inkoop/exact.mjs:1-17`). Het scherm is Geld › Inkoop (`#inkoop`), in Command en op
`/sales` (`sales/schermen.js:1701-1826`, `app.js:368`, `sales/sales.js:148`); op het portaal alleen voor de eigenaar
(`server.mjs:301`).

## Afbakening en bestanden

Erbij: de lijst van inkoopfacturen, de labelronde, het lezen van de PDF, aanvullen, IBAN bevestigen, status, betaalbatch, instellingen
betalen, project kiezen, het vak Inkoop op de projectpagina, de bijlage, de Exact-mail voor inkoop, het verplaatsen van de labels, het
terugvullen uit oude mail en het zetten van het Exact-adres op de pc.

In de bestanden van deze module staat ook de verzending van verkoopfacturen naar Exact (`verkoopRonde`, `inkoop/exact.mjs:164-227`).
Die is hier beschreven (INK-22), maar hoort inhoudelijk bij [Facturen](../facturen/facturen.md).

Niet erbij (zie [koppelingen](koppelingen.md)): de mailweging en de beleidssleutels (module `mail-weging-en-concepten`), de
Gmail-koppelingen zelf (`gmail.mjs`, `mail/gmail/`; module `mail-kern`), de relay (`klantportaal/smtp.mjs`; module `klantportaal`),
inkooporders en PO (module `orders-en-po`), verkoopfacturen (module `facturen`), AMEX (module `bank-en-amex`), de regel
`inkoop_verval` (module `regels-en-ketens`), Financiën (module `prive`) en de projectpagina als geheel (module `projecten`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `inkoop/inkoop.mjs` | Keuring, vastleggen, labelronde, PDF-ronde, terugvullen, de twaalf routes | 435 |
| `inkoop/exact.mjs` | Exact-mail voor inkoop, labels verplaatsen, verkoop naar Exact, commando voor de adressen | 256 |
| `inkoop/batch.mjs` | IBAN-controle, klaar om te betalen, verrekenen, splitsen, pain.001 (puur) | 96 |
| `inkoop/pdf.mjs` | Factuurvelden uit de PDF-tekst (puur) | 126 |
| `inkoop/toets.mjs` | Moduletoets | 575 |
| `scripts/inkoop.mjs` | Terugvullen vanaf de pc (`npm run inkoop`) | 20 |
| `sales/schermen.js` | Het scherm Inkoop met vensters | 2238 (deel: 1564-1826) |
| `server.mjs` | Import, routes, sloten, twee achtergrondtaken | (deel) |
| `werk/scherm.js` | Het vak Inkoop op de projectpagina | (deel: 2247, 3666-3677) |
| `migraties/1059-inkoopfactuur.sql` | Tabel `inkoopfactuur`, sleutel `inkoopfactuur` op schaduw | 39 |
| `migraties/1233-inkoop-label.sql` | Kolommen voor het Gmail-label | 15 |
| `migraties/1234-inkoop-betalen.sql` | Betaalgegevens, tabel `inkoop_leverancier` | 23 |
| `migraties/1235-inkoop-pdf.sql` | `pdf_gelezen_op`, `pdf_code` | 5 |
| `migraties/1314-inkoop-exact.sql` | Tabel `inkoop_exact` | 21 |
| `migraties/1315-verkoop-exact.sql` | Tabel `factuur_exact` | 11 |
| `migraties/1375-harvest-betaald-portaal.sql` | Tabel `harvest_exact` en het moment van betaald zetten | 40 |
| `migraties/1448-inkoop-label-verplaatst.sql` | `label_verplaatst_op`, `label_poging_op` | 6 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:156-157` (import), `server.mjs:944` (de routes),
`server.mjs:301` (het slot op het portaal), `server.mjs:321-322` en `server.mjs:524` (geld alleen voor de eigenaar),
`server.mjs:1963-1983` (de taken `inkoop-label` en `inkoop-exact`); `app.js:114-118` en `app.js:368` (het scherm in Command en de
doorverwijzing naar `/sales`), `app.js:560` (het menu); `sales/sales.js:148` en `sales/sales.js:155`; `mail/acties.mjs:261` en
`mail/acties.mjs:330-335` (de haak in de mailactieronde).

Gelezen, helemaal: `inkoop/inkoop.mjs`, `inkoop/exact.mjs`, `inkoop/batch.mjs`, `inkoop/pdf.mjs`, `scripts/inkoop.mjs`, de acht
migraties hierboven. Gelezen, deels: `inkoop/toets.mjs` (de koppen van de blokken en de regels over routes, batch en Exact);
`sales/schermen.js` (990-1000, 1040-1070, 1564-1826); `server.mjs` (255-340, 1395-1410, 1526-1556, 1756-1768, 1955-1990 en de
regels die op `inkoop` zoeken oplevert); `app.js` (110-135, 368, 380-395, 555-562); `werk/scherm.js` (267, 2247, 3650-3677);
`mail/acties.mjs` (85-86, 261, 326-336); `gmail.mjs` (215-275); `regels/kern.mjs` (90-106); `regels/routes.mjs` (44-46);
`financien/routes.mjs` (104-110); `scripts/mail.mjs` (105-120); `CLAUDE.md` (310-318, 1130-1140, 1738-1743, 3049);
`docs/ontwerp-exact-doorsturen.md` (1-6 en de regels die op `inkoop` zoeken oplevert).

Niet gelezen: `mail/gmail/index.mjs` (`factuurLabel`, `draadInkomend`), `klantportaal/smtp.mjs` (de relay), `po/po.mjs`
(`pdfTekst`), `dag/routes.mjs` (`bestandSoort`), `amex/amex.mjs` behalve de import; deze staan bij een andere module. De
plannen waar de code naar verwijst (`plan inkoopfacturen en betaaloverzicht`) en de root-`CLAUDE.md` (secties "Zoeken en
inkoopfacturen" en "Inkoopfactuur naar Exact") staan buiten de repo.

## Wie mag wat

De rij rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]`.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `factuur.lezen` (admin, finance; alleen het account van de eigenaar houdt het) | De lijst, het vak Inkoop op een project, de bijlage | `inkoop/inkoop.mjs:243`, `inkoop/inkoop.mjs:246`, `inkoop/inkoop.mjs:256`, `inkoop/inkoop.mjs:416`; rollen `migraties/011-facturen.sql:100`; slot `server.mjs:321-322`, `server.mjs:524` |
| `factuur.betaling` (admin, finance; alleen het account van de eigenaar houdt het) | Aanvullen, IBAN bevestigen, status, batch, instellingen betalen, Exact aan of uit, project kiezen, Nu verversen, Lees uit PDF | `inkoop/inkoop.mjs:265`, `:278`, `:288`, `:312`, `:323`, `:338`, `:368`, `:382`, `:393`; rollen `migraties/015-factuur-mail-betaling.sql:48` |
| Het agent-account (`ik.agent`) | Niets: elke route geeft 404 | `inkoop/inkoop.mjs:243`, `server.mjs:1542` |
| Het portaal (`portal.dztechnologies.dev`) | De routes staan alleen in de lijst voor de eigenaar | `server.mjs:301`, `server.mjs:1550` |
| De bijlage | Alleen wie de mailbox van het bericht gekoppeld heeft (`mailbox_grants`) | `inkoop/inkoop.mjs:419-423` |
| Het vak Inkoop op de projectpagina | Alleen getoond met `cc.eigenaar` (`baas()`) | `werk/scherm.js:267`, `werk/scherm.js:2247` |
| Wie op de pc werkt | Het Exact-adres zetten en terugvullen, met een commando | `inkoop/exact.mjs:229-256`, `scripts/inkoop.mjs:1-20` |

Zonder recht geeft elke route 404, niet 403 (`inkoop/inkoop.mjs:243`).

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| INK-01 | Een factuurmail vastleggen uit de weging | alleen schaduw (sleutel `inkoopfactuur`, begin `schaduw`) | [ink-01-factuurmail-vastleggen-uit-de-weging.md](functionaliteiten/ink-01-factuurmail-vastleggen-uit-de-weging.md) |
| INK-02 | Nieuwe facturen uit het Gmail-label | sleutel `inkoopfactuur` (begin `schaduw`) | [ink-02-nieuwe-facturen-uit-het-gmail-label.md](functionaliteiten/ink-02-nieuwe-facturen-uit-het-gmail-label.md) |
| INK-03 | Betaald als het label weg is | sleutel `inkoopfactuur` (begin `schaduw`) | [ink-03-betaald-als-het-label-weg-is.md](functionaliteiten/ink-03-betaald-als-het-label-weg-is.md) |
| INK-04 | Nu verversen | aan; werkt alleen met de sleutel niet op `uit` | [ink-04-nu-verversen.md](functionaliteiten/ink-04-nu-verversen.md) |
| INK-05 | Factuurvelden uit de PDF lezen in de ronde | sleutel `inkoopfactuur` (begin `schaduw`) | [ink-05-factuurvelden-uit-de-pdf-in-de-ronde.md](functionaliteiten/ink-05-factuurvelden-uit-de-pdf-in-de-ronde.md) |
| INK-06 | Lees uit PDF op een klik | aan | [ink-06-lees-uit-pdf-op-een-klik.md](functionaliteiten/ink-06-lees-uit-pdf-op-een-klik.md) |
| INK-07 | Het overzicht Inkoop | aan | [ink-07-het-overzicht-inkoop.md](functionaliteiten/ink-07-het-overzicht-inkoop.md) |
| INK-08 | Meldingen per factuur | aan | [ink-08-meldingen-per-factuur.md](functionaliteiten/ink-08-meldingen-per-factuur.md) |
| INK-09 | Aanvullen: de betaalgegevens | aan | [ink-09-aanvullen-de-betaalgegevens.md](functionaliteiten/ink-09-aanvullen-de-betaalgegevens.md) |
| INK-10 | IBAN bevestigen per leverancier | aan | [ink-10-iban-bevestigen-per-leverancier.md](functionaliteiten/ink-10-iban-bevestigen-per-leverancier.md) |
| INK-11 | Klaar om te betalen en mogelijk dubbel | aan | [ink-11-klaar-om-te-betalen-en-mogelijk-dubbel.md](functionaliteiten/ink-11-klaar-om-te-betalen-en-mogelijk-dubbel.md) |
| INK-12 | Status zetten: Gecontroleerd, Betaald, Ongedaan | aan | [ink-12-status-zetten.md](functionaliteiten/ink-12-status-zetten.md) |
| INK-13 | Een betaalbatch maken (pain.001) | aan | [ink-13-een-betaalbatch-maken.md](functionaliteiten/ink-13-een-betaalbatch-maken.md) |
| INK-14 | Instellingen betalen: eigen IBAN en maximum | aan | [ink-14-instellingen-betalen.md](functionaliteiten/ink-14-instellingen-betalen.md) |
| INK-15 | De Exact-mail aan- of uitzetten | aan; aan kan pas met een adres | [ink-15-de-exact-mail-aan-of-uitzetten.md](functionaliteiten/ink-15-de-exact-mail-aan-of-uitzetten.md) |
| INK-16 | Een betaalde factuur naar Exact | schaduw tot `inkoop_exact.aan` waar is | [ink-16-een-betaalde-factuur-naar-exact.md](functionaliteiten/ink-16-een-betaalde-factuur-naar-exact.md) |
| INK-17 | Labels verplaatsen bij Betaald | alleen met de sleutel `inkoopfactuur` op `aan` | [ink-17-labels-verplaatsen-bij-betaald.md](functionaliteiten/ink-17-labels-verplaatsen-bij-betaald.md) |
| INK-18 | Een project kiezen voor facturen | aan | [ink-18-een-project-kiezen-voor-facturen.md](functionaliteiten/ink-18-een-project-kiezen-voor-facturen.md) |
| INK-19 | Het vak Inkoop op de projectpagina | aan | [ink-19-het-vak-inkoop-op-de-projectpagina.md](functionaliteiten/ink-19-het-vak-inkoop-op-de-projectpagina.md) |
| INK-20 | De bijlage openen | aan | [ink-20-de-bijlage-openen.md](functionaliteiten/ink-20-de-bijlage-openen.md) |
| INK-21 | Terugvullen uit oude mail en het Exact-adres zetten op de pc | aan (commando) | [ink-21-commandos-op-de-pc.md](functionaliteiten/ink-21-commandos-op-de-pc.md) |
| INK-22 | Verkoopfacturen naar Exact | schaduw tot `verkoop_exact.aan` waar is | [ink-22-verkoopfacturen-naar-exact.md](functionaliteiten/ink-22-verkoopfacturen-naar-exact.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

Geen `offline-en-toestellen.md`: het scherm bewaart niets op het toestel behalve de keuze van het filter en de selectie in het geheugen
van de pagina (`sales/schermen.js:1570-1571`); er is geen wachtrij.

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/inkoop.mjs` | `uitrol-en-bewaking` | 1 | 1 |
