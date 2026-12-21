# Offertes: flags en instellingen

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Schakelaars

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| Beleid `offerteconcept` (`mail_actie_beleid`, geen `feature_flag`) | Het offerteconcept uit de mail (OFF-10): alleen bij `aan` doet de ronde iets | `schaduw` | `migraties/983-notion-producten.sql:21`, `offerte-uit-mail.mjs:88` |
| `sales.eigen_pipeline` | Volgens het commentaar de eigen deal-tabel; de routes daarvoor zijn sinds 15 november 2026 weg uit `sales.mjs`. In deze module geen gebruik meer | `false` | `sales.mjs:2`, `sales.mjs:1237`; flag in `006-koppelingen-en-flags.sql` (volgens [inventaris/vlaggen.md](../../../inventaris/vlaggen.md)) |
| `mcp.offerte` | Of de Claude-koppeling offertes kent; in deze module niet gelezen | `false` | `migraties/1112-mcp-groepen.sql:7` |
| `UREN_PYTHON` (omgeving) | Welke Python de kit, de lezer en het verkleinen gebruikt; zonder deze variabele een vast pad op de machine | (vast pad) | `sales.mjs:35`, `producten.mjs:13` |
| `UREN_PG` (omgeving) | Is hij gezet, dan draait de taak `offertemail` niet; het beheerscript van OFF-40 verbindt er dan mee, anders als `dzt_uren` met het wachtwoord uit de store | niet gezet | `server.mjs:2262`, `scripts/offerte-versie-samenvoegen.mjs:10`, `db.mjs:17-21` |
| `--doe` (argument van het beheerscript) | Alleen met `--doe` wordt het samenvoegen van OFF-40 doorgevoerd; zonder is het een dry run die wordt teruggedraaid | zonder | `scripts/offerte-versie-samenvoegen.mjs:8`, `scripts/offerte-versie-samenvoegen.mjs:44` |

`vlag` wordt in `sales.mjs` geïmporteerd maar niet aangeroepen (`sales.mjs:19`; zoeken op `vlag(` gaf niets).

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Geldig tot bij een nieuwe offerte | vandaag plus 30 dagen | `sales.mjs:429` |
| Nummer | `OF-<jaar><volgnr>`, minstens twee cijfers | `sales.mjs:426` |
| Onderdelen bij opstellen | 1 tot 6 | `sales.mjs:887` |
| Producten in de wizard | 1 tot 20, aantal 1 tot 10.000 | `sales.mjs:965-967` |
| Producten per onderdeel | 1 tot 20, aantal 1 tot 100.000 | `producten.mjs:74-76` |
| Regels bij wijzigen | hooguit 20 | `sales.mjs:994` |
| Opmerkingen, waarschuwingen, verboden | 20, 10, 50 (bij opstellen 15, 10, 30 opgegeven en samen hooguit 50) | `sales.mjs:1006`, `sales.mjs:928`, `sales.mjs:932-933` |
| Open punten | hooguit 20 | `migraties/983-notion-producten.sql:15`, `sales.mjs:951`, `sales.mjs:975` |
| Hoofdstukken | hooguit 8; tabel 2 tot 6 kolommen, 1 tot 15 rijen | `offerte-hoofdstuk.mjs:21`, `offerte-hoofdstuk.mjs:30-31` |
| Tekeningen | hooguit 16; verkleind tot 1600 px en 3 MB | `sales.mjs:1036`, `sales.mjs:1042-1043` |
| Productfoto | verkleind tot 600 px en 1 MB; download hooguit 10 MB, drie doorverwijzingen, 15 s | `producten.mjs:214-216`, `producten.mjs:242-247`, `producten.mjs:480` |
| PDF maken | één tegelijk, gestopt na 150 s | `sales.mjs:145-158` |
| Pagina's in de controle | 3, of 10 bij lang of met hoofdstukken | `offerte_pdf.py:35`, `offerte_pdf.py:96` |
| Import-PDF | hooguit 6 MB; lezen hooguit 20 s | `sales.mjs:490`, `sales.mjs:474` |
| HTML bij een import | 20 tot 800.000 tekens | `sales.mjs:765` |
| HTML uit de kit | 20 tot 6.000.000 tekens | `sales.mjs:1098` |
| Gevonden bedragen bij een import | hooguit 40 | `offerte_lees.py:165-177` |
| Harvest wachten | 20 s | `sales.mjs:596` |
| Familie voor een versievoorstel | de laatste 300 imports zonder akkoord | `sales.mjs:737-738` |
| Lessen | 5 tot 300 tekens, hooguit 30 | `sales.mjs:1185-1187` |
| Wachttijd voor weggegooid in Gmail | 30 minuten | `sales.mjs:358` |
| Gmail-concept | hooguit vijf adressen, onderwerp 300, tekst 5000 | `sales.mjs:1217-1218` |
| Mailactie uit de mail | niet ouder dan 7 dagen; mail tot 12.000 tekens; hooguit 12 regels van het model | `offerte-uit-mail.mjs:91`, `offerte-uit-mail.mjs:108`, `offerte-uit-mail.mjs:64` |
| Betalingsschema | 1 tot 6 termijnen, samen 100 procent; standaard 40/40/20 | `termijnen.mjs:37-39`, `termijnen.mjs:15` |
| Opslag en korting | opslag 100 tot 300; korting 0 tot 90 | `producten.mjs:311`, `producten.mjs:380-381` |
| Prijs ouder dan een jaar | waarschuwing | `producten.mjs:147`, `app.js:2630` |
| Marge in de review | let op onder twintig procent | `offerte-regels.mjs:63-64` |
| Uurtarief en uren van de werkregel | vaste waarden (prijsbeleid, niet overgenomen) | `offerte-regels.mjs:12`, `offerte-regels.mjs:30-32` |
| Tarieven en uren van de Care-calculatie | vaste waarden uit Strategie B.2 (niet overgenomen) | `rekenaar.js:24-44` |

## Op het toestel

De Sales-schil bewaart niets op het toestel (`sales/sales.html:6-8`, `sales/sales.js:6-7`). De zoekterm en filters van de lijst staan in het
adres (`sales/schermen.js:321`). `st.calcKlant` houdt in het geheugen van de pagina de klant vast van de wizard naar de calculatie
(`sales/schermen.js:592`, `sales/schermen.js:690`).
