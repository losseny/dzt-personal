# Inkoop: flags en instellingen

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Schakelaars

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `mail_actie_beleid` `inkoopfactuur` (`uit`, `schaduw`, `aan`) | `uit`: geen haak, geen labelronde, geen terugvullen. `schaduw`: rijen worden vastgelegd maar zijn nergens te zien. `aan`: de labelronde maakt zichtbare rijen; alleen dan worden labels verplaatst (INK-17). De haak uit de weging legt ook op `aan` alleen in de schaduw vast | `schaduw` | `migraties/1059-inkoopfactuur.sql:33-35`; `inkoop/inkoop.mjs:15`, `inkoop/inkoop.mjs:96`, `inkoop/inkoop.mjs:113-114`, `inkoop/exact.mjs:117-118`, `mail/acties.mjs:332` |
| `instelling` `inkoop_exact`.`aan` | De Exact-mail voor inkoop echt versturen; uit is `schaduw` | geen rij (uit); het adrescommando zet `aan` op false | `inkoop/exact.mjs:29-30`, `inkoop/exact.mjs:81`, `inkoop/exact.mjs:238` |
| `instelling` `verkoop_exact`.`aan` | Verkoop naar Exact echt versturen; uit is `schaduw` | geen rij (uit) | `inkoop/exact.mjs:184-185`, `inkoop/exact.mjs:207`, `inkoop/exact.mjs:214` |
| vlag `mail.gmail` | Zet de DZT Mail-koppeling aan of uit voordat de labels worden verplaatst | false (`inventaris/vlaggen.md`) | `inkoop/exact.mjs:148` |

De sleutel `inkoopfactuur` zet je met `npm run mail -- acties inkoopfactuur schaduw|aan|uit` (`migraties/1059-inkoopfactuur.sql:33`,
`scripts/inkoop.mjs:5`, `scripts/mail.mjs:119`). Welke stand de sleutel en de instellingen in productie hebben, is `[onbekend]`.

## Instellingen

| Sleutel | Wat | Hoe gezet | Vindplaats |
|---|---|---|---|
| `inkoop_betalen` | Eigen IBAN per entiteit, maximum per batchbestand | Venster Instellingen betalen (INK-14) | `inkoop/inkoop.mjs:322-335` |
| `inkoop_exact`.`adres` | Het inkoopadres van Exact | Alleen met `node inkoop/exact.mjs adres …` (INK-21) | `inkoop/exact.mjs:235-242` |
| `verkoop_exact`.`adres` | Het verkoopadres van Exact | Alleen met `node inkoop/exact.mjs verkoop …` | `inkoop/exact.mjs:243-251` |
| `inkoop_label`.`laatste` | Tijd van de vorige labelronde | Door de ronde | `inkoop/inkoop.mjs:176-177` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Labelronde | eens per `3 * 864e5` ms | `inkoop/inkoop.mjs:101` |
| Vangnet lege labellijst | 3 open labelrijen | `inkoop/inkoop.mjs:125` |
| Kopregels per nieuw gesprek | de laatste 10 berichten | `inkoop/inkoop.mjs:138` |
| Gmail-zoekopdracht | 10 pagina's van 500 | `gmail.mjs:251-252` |
| PDF's per labelronde | 30 | `inkoop/inkoop.mjs:167` |
| PDF-delen per bericht | 3, elk tot 10 MB | `inkoop/inkoop.mjs:194-195`, `inkoop/exact.mjs:53` |
| Rijen in de lijst | 500 | `inkoop/inkoop.mjs:34` |
| Projecten in de keuzelijst | 1000 | `inkoop/inkoop.mjs:251` |
| Rijen in het vak op de projectpagina | 200 | `inkoop/inkoop.mjs:259` |
| Ids per batch en per projectkeuze | 200 | `inkoop/inkoop.mjs:267`, `inkoop/inkoop.mjs:340` |
| Factuurnummer, tenaamstelling, kenmerk | 35, 70, 140 tekens | `inkoop/inkoop.mjs:294`, `:298-299`; `migraties/1234-inkoop-betalen.sql:5-10` |
| Leverancier, onderwerp | 200, 300 tekens | `inkoop/inkoop.mjs:75-76`; `migraties/1059-inkoopfactuur.sql:10-12` |
| Wachttijd Exact (Ongedaan) | `WACHT_MS = 15_000` | `inkoop/exact.mjs:24` |
| Pogingen per Exact- of labelronde | 20 | `inkoop/exact.mjs:67`, `inkoop/exact.mjs:116`, `inkoop/exact.mjs:193` |
| Doorgestuurd-label zoeken | `newer_than:120d` | `inkoop/exact.mjs:23` |
| Labelpoging | hooguit één per uur | `inkoop/exact.mjs:120` |
| Berichten per gesprek bij verplaatsen | 100 | `inkoop/exact.mjs:147` |
| Verkoop verstuurd vanaf | `2026-11-27` | `inkoop/exact.mjs:180` |
| Verkoop betaald vanaf | `2026-12-04` | `inkoop/exact.mjs:179` |
| Terugvullen | standaard 90 dagen, 1 tot 365 | `inkoop/inkoop.mjs:221`, `scripts/inkoop.mjs:10-11` |
| PDF: factuurdatum terugzoeken | 60 dagen voor ontvangst | `inkoop/pdf.mjs:101` |
| PDF: vervaldatum zoeken | tot 120 dagen na factuurdatum | `inkoop/pdf.mjs:104` |
| PDF: btw | 21% of 9%, één cent speling | `inkoop/pdf.mjs:38` |

## Op het toestel

Niets in de opslag van de browser. De keuze van het filter (`inkoopFilter`) en de selectie (`inkoopGekozen`) staan alleen in het
geheugen van de pagina (`sales/schermen.js:1570-1571`).
