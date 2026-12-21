# Payroll: gegevens

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `payroll_maand` | Eén rij per verloningsmaand: `maand` (sleutel, `YYYY-MM`), `draft_id` (het voorstel aan het salarisbureau), `gemaakt`, `pdf` (de totalen als PDF), `gmail_auto` en `gmail_auto_op` (de stand van de ene automatische poging) | `migraties/1171-payroll.sql:2-6`, `migraties/1176-payroll-pdf.sql:4`, `migraties/1541-payroll-gmail.sql:6` | `payroll/payroll.mjs:164`, `payroll/payroll.mjs:205-206`, `payroll/payroll.mjs:211`, `payroll/payroll.mjs:252-253`, `payroll/payroll.mjs:273`, `payroll/payroll.mjs:286`, `payroll/payroll.mjs:296` |
| `payroll_overzicht` | Eén rij per maand en medewerker (`UNIQUE (maand, gebruiker_id)`): `id`, `maand`, `gebruiker_id`, `pdf` (zijn overzicht), `draft_id`, `gemaakt`, `gmail_auto`, `gmail_auto_op` | `migraties/1172-payroll-overzicht.sql:4-12`, `migraties/1541-payroll-gmail.sql:7` | `payroll/payroll.mjs:187`, `payroll/payroll.mjs:195-196`, `payroll/payroll.mjs:200`, `payroll/payroll.mjs:250-251`, `payroll/payroll.mjs:273`, `payroll/payroll.mjs:285`, `payroll/payroll.mjs:295` |

Een rij in `payroll_maand` met alleen een PDF en geen `draft_id` is een ronde die halverwege stopte
(`migraties/1176-payroll-pdf.sql:3`).

## Tabellen van andere modules

| Tabel | Wat de module ermee doet | Vindplaats |
|---|---|---|
| `uur` | Leest minuten, taak, project en notitie per medewerker in de periode | `payroll/payroll.mjs:169-172`, `payroll/payroll.mjs:191-193`, `payroll/payroll.mjs:235` |
| `uur_week` | Leest de weekstand voor de waarschuwing | `payroll/payroll.mjs:236-238` |
| `taak` | Leest de naam (training) | `payroll/payroll.mjs:172`, `payroll/payroll.mjs:192` |
| `project` | Leest de naam voor het overzicht van de medewerker | `payroll/payroll.mjs:192` |
| `rit` | Leest datum, bestemming, vervoer, betaald, km en kosten | `payroll/payroll.mjs:176-177` |
| `rit_tarief` | Leest het km-tarief van de dag via `TARIEF_OP` | `payroll/payroll.mjs:176`, `ritten.mjs:144` |
| `declaratie` | Leest privé betaalde bonnen die geen concept zijn, met de stand | `payroll/payroll.mjs:179-180` |
| `gebruiker` | Leest naam, e-mail en actief; zoekt de eigenaar op | `payroll/payroll.mjs:169-172`, `payroll/payroll.mjs:255`, `payroll/payroll.mjs:285`, `server.mjs:2034` |
| `app_users` | De gebruiker van de eigenaar in DZT Mail; de eigenaar van een concept | `payroll/payroll.mjs:165`, `payroll/payroll.mjs:263` |
| `mailbox_grants`, `mailboxes` | De mailbox van de eigenaar met een editor-recht | `payroll/payroll.mjs:165-166` |
| `mail_drafts` | Schrijft via `concepten`; zet `bron` en `voorstel`; leest de stand; zet de waarschuwing voor `body_text` | `payroll/payroll.mjs:152-155`, `payroll/payroll.mjs:263`, `payroll/payroll.mjs:268` |
| `feature_flag` | Leest `payroll.gmail.auto` | `payroll/payroll.mjs:243` |

`mail_drafts.voorstel` mag `payroll` zijn sinds `migraties/1171-payroll.sql:7-8`; latere migraties behielden die waarde
(`migraties/1316-voortgang.sql:35`, `migraties/1391-oplevering-mailvoorstel.sql:4`). De verwijzing naar de PDF staat in
`mail_drafts.bijlage` (`migraties/1136-po.sql:37`).

## Eenheden en vaste afspraken

- Uren in minuten (`duur_min`), getoond als decimale uren met twee cijfers (`payroll/payroll.mjs:50`).
- Afstand in hectometers (`km_hm`), getoond als km met één decimaal (`payroll/payroll.mjs:51`, `migraties/016-ritten.sql:14`).
- Bedragen in centen, gerekend als `BigInt` (`payroll/payroll.mjs:66`, `payroll/payroll.mjs:73-76`), getoond met `eurTekst`
  (`payroll/payroll.mjs:21`).
- Maand als tekst `YYYY-MM`, de verloningsmaand (`migraties/1171-payroll.sql:3`, `payroll/payroll.mjs:38-39`).
- Datums in de tijdzone `Europe/Amsterdam` (`payroll/payroll.mjs:162`, `payroll/payroll.mjs:244`).
- Waarden van `gmail_auto`: `bezig`, `ok`, `weg`, `al_in_gmail`, `adres_tweeling`, `gmail_fout`, een foutcode van `zetInGmail`, of
  `voor_regel` voor rijen van vóór migratie 1541 (`payroll/payroll.mjs:250-273`, `migraties/1541-payroll-gmail.sql:8-9`).
