# Module: Payroll

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de
hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Payroll zet de gewerkte uren en reiskosten van medewerkers die per uur worden betaald één keer per verloningsmaand klaar
voor het salarisbureau (in de code `PAYROLL` en de sleutel `vcsw`, adres niet overgenomen). Een uurtaak van de server maakt vanaf de
17e twee soorten mailvoorstellen in DZT Mail van de eigenaar: één aan het salarisbureau met de totalen per medewerker en per
medewerker één met zijn eigen overzicht, elk met een PDF als bijlage (`payroll/payroll.mjs:1-19`). De voorstellen staan in Command bij
de mailvoorstellen met het label "uren voor payroll" (`app.js:4609`). Sinds 18 december 2026 zet dezelfde taak ze op de 17e om 09:00
vanzelf als concept in Gmail; versturen blijft een klik van de eigenaar (`payroll/payroll.mjs:215-222`). Er is geen eigen scherm en
geen eigen route.

## Afbakening en bestanden

Erbij: de verloningsperiode, wie meetelt, het rekenen van uit te betalen uren en reiskosten, de teksten en PDF's van beide voorstellen,
de maandronde, de ontvangerscontrole van de PDF-bijlage en het vanzelf naar Gmail zetten met de waarschuwing bij open weken.

Niet erbij (zie [koppelingen](koppelingen.md)): het schrijven en goedkeuren van uren en weken (Uren), ritten, km-tarieven en het
bedrag per rit (Ritten en reiskosten), bonnen en de declaratiebundel naar het salarisbureau (Declaraties), het maken, tonen, aanpassen
en versturen van mailconcepten en het zetten in Gmail (DZT Mail: `mail-weging-en-concepten` en `mail-kern`), de PDF-maker
`maakPdf` en `eurTekst` (Facturen), het register `elke` (Achtergrond en AI).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `payroll/payroll.mjs` | Periode, rekenregels, teksten, PDF-opmaak, de maandronde `payrollRonde`, het vanzelf naar Gmail zetten `naarGmail`, de ontvangerscontrole `overzichtFout` en `overzichtPdf`; met een eigen toets achter `--toets` | 368 |
| `payroll/toets-gmail.mjs` | Toets van `naarGmail` tegen een toetsdatabase | 86 |
| `server.mjs` | De import van de module en de uurtaak `payroll` | 2411 (deel) |
| `migraties/1171-payroll.sql` | Tabel `payroll_maand`, `voorstel = 'payroll'` in `mail_drafts` | 8 |
| `migraties/1172-payroll-overzicht.sql` | Tabel `payroll_overzicht` | 12 |
| `migraties/1176-payroll-pdf.sql` | Kolom `payroll_maand.pdf` | 4 |
| `migraties/1541-payroll-gmail.sql` | Kolommen `gmail_auto` en `gmail_auto_op`, flag `payroll.gmail.auto` | 13 |
| `migraties/terug/1541-payroll-gmail.sql` | Terugdraaien van 1541 | 4 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:175` (import), `server.mjs:2007` (commentaar),
`server.mjs:2033-2040` (de taak `payroll`); `achtergrond.mjs:47` (soort `regel`); `app.js:4609` en `app.js:4775` (het label van het
voorstel in Command); `mail/naar-gmail.mjs:11`, `mail/naar-gmail.mjs:28-36` (de PDF-bijlage bij Zet in Gmail);
`mail/stapel.mjs:324` (de bijlage bij Pas aan); `package.json:18` (de toetsketen).

Gelezen, helemaal: `payroll/payroll.mjs`, `payroll/toets-gmail.mjs`, de vijf migraties hierboven.

Gelezen, deels: `server.mjs` (175-177, 316, 1738-1746, 2000-2046, 2261-2262); `mail/naar-gmail.mjs` (1-100); `mail/stapel.mjs`
(318-328); `mail/concepten.mjs` (143, 163, 274-283); `mail/domain.mjs` (39-40); `app.js` (4605-4612, 4775); `achtergrond.mjs` (47,
60, 140-150); `ritten.mjs` (17, 144); `factuur_pdf.mjs` (18-20, 123-125); `geld.mjs` (39); `declaraties/toets.mjs` (161-172);
`migraties/001-basis.sql` (56-61); `migraties/016-ritten.sql` (12-32); `migraties/1136-po.sql` (37); `migraties/1321-declaratie-akkoord.sql`
(30); `CLAUDE.md` (2996-3060, 3308); `package.json` (18).

Niet gelezen: de rest van `mail/` (`concepten.maak`, de stapel, het versturen); `ritten.mjs` buiten de twee regels (`kmBedrag`);
`declaraties/bundel.mjs` (alleen de koppen via zoeken); `docs/` (zoeken op payroll gaf alleen een veld in een bouwplan, geen
beschrijving van deze module).

## Wie mag wat

De module heeft geen route en geen eigen recht. Alles loopt in de servertaak namens de eigenaar.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`EIGENAAR`, adres niet overgenomen) | Is de afzender: de voorstellen komen in zijn mailbox, op zijn naam (`app_users`) | `server.mjs:316`, `server.mjs:2034`, `payroll/payroll.mjs:165-166` |
| Editor van de mailbox van de eigenaar | De ronde zoekt een `mailbox_grants` met `role = 'editor'` op de mailbox met het adres van de eigenaar; zonder die rij geen voorstel (`geen_mailbox`) | `payroll/payroll.mjs:165-167` |
| De eigenaar van het concept | Zet in Gmail, ook vanzelf, alleen voor de eigenaar van het concept met een editor-recht op de mailbox | `mail/naar-gmail.mjs:78-79`, `payroll/payroll.mjs:263`, `payroll/payroll.mjs:269` |
| Medewerkers in `PER_UUR` (namen niet overgenomen) | Krijgen een eigen voorstel met hun overzicht; staan in de totalen aan het salarisbureau | `payroll/payroll.mjs:25`, `payroll/payroll.mjs:172` |

## Functionaliteiten

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PAY-01 | De verloningsperiode van de 17e tot en met de 16e | aan | [pay-01](functionaliteiten/pay-01-de-verloningsperiode.md) |
| PAY-02 | Wie in de payroll meetelt | aan | [pay-02](functionaliteiten/pay-02-wie-meetelt.md) |
| PAY-03 | Uit te betalen uren: training voor de helft, schooldagen niet | aan | [pay-03](functionaliteiten/pay-03-uit-te-betalen-uren.md) |
| PAY-04 | Reiskosten uit de ritten | aan | [pay-04](functionaliteiten/pay-04-reiskosten-uit-de-ritten.md) |
| PAY-05 | Bonnen tonen zonder ze te tellen | aan | [pay-05](functionaliteiten/pay-05-bonnen-tonen-zonder-te-tellen.md) |
| PAY-06 | De maandronde maakt de voorstellen | aan | [pay-06](functionaliteiten/pay-06-de-maandronde.md) |
| PAY-07 | Het voorstel aan het salarisbureau met de totalen | aan | [pay-07](functionaliteiten/pay-07-voorstel-aan-het-salarisbureau.md) |
| PAY-08 | Het eigen overzicht voor de medewerker | aan | [pay-08](functionaliteiten/pay-08-eigen-overzicht-voor-de-medewerker.md) |
| PAY-09 | De PDF in huisstijl | aan | [pay-09](functionaliteiten/pay-09-de-pdf-in-huisstijl.md) |
| PAY-10 | Het voorstel in Command en Zet in Gmail op eigen klik | aan | [pay-10](functionaliteiten/pay-10-voorstel-in-command-en-zet-in-gmail.md) |
| PAY-11 | De ontvangerscontrole van de PDF-bijlage | aan | [pay-11](functionaliteiten/pay-11-ontvangerscontrole-van-de-bijlage.md) |
| PAY-12 | Vanzelf als concept in Gmail op de 17e om 09:00 | achter de flag `payroll.gmail.auto` (beginwaarde true) | [pay-12](functionaliteiten/pay-12-vanzelf-naar-gmail.md) |
| PAY-13 | Waarschuwing bij een week die niet is goedgekeurd | achter de flag `payroll.gmail.auto` (beginwaarde true) | [pay-13](functionaliteiten/pay-13-waarschuwing-bij-open-weken.md) |
| PAY-14 | Uitkomst en log van de taak | aan | [pay-14](functionaliteiten/pay-14-uitkomst-en-log-van-de-taak.md) |

Een bestand `offline-en-toestellen.md` ontbreekt: de module heeft geen scherm en bewaart niets op een toestel.

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags, vaste waarden en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern en Claude | [koppelingen.md](koppelingen.md) |
| Besluiten en wie ze nam | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |
