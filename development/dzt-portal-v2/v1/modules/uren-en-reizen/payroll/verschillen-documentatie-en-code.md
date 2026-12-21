# Payroll: verschillen tussen documentatie en code

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Nr | Wat de documentatie of het commentaar zegt | Wat de code doet | Vindplaatsen |
|---|---|---|---|
| 1 | Het commentaar bij de taak: een voorstel aan het salarisbureau met "uren, reiskosten, bonnen" en "nooit Gmail" | Bonnen tellen niet mee sinds 27 november 2026; dezelfde taak zet de voorstellen sinds 18 december 2026 vanzelf in Gmail | `server.mjs:2007`; `payroll/payroll.mjs:181`, `server.mjs:2036-2038` |
| 2 | De kop van het bestand: aan het salarisbureau per medewerker ook "voorgeschoten bonnen" | `reisSom` krijgt een lege lijst bonnen; het commentaar vijf regels lager zegt dat ook | `payroll/payroll.mjs:10`; `payroll/payroll.mjs:15-16`, `payroll/payroll.mjs:181` |
| 3 | Migratie 1171: "Vanaf de 10e" en "nooit vanzelf in Gmail" | De ronde begint op de 17e; sinds migratie 1541 gaat het vanzelf naar Gmail | `migraties/1171-payroll.sql:1`; `payroll/payroll.mjs:44`, `payroll/payroll.mjs:242-277` |
| 4 | Migratie 1176: het overzicht voor het salarisbureau met "eventuele bonnen ook" | Bonnen staan niet in de PDF van het salarisbureau | `migraties/1176-payroll-pdf.sql:1`; `payroll/payroll.mjs:141-149` |
| 5 | Migratie 1541 en de toelichting van de flag: in het weekend "de eerstvolgende werkdag" | `gmailDag` schuift alleen zaterdag en zondag op naar de maandag; een feestdag wordt niet bekeken | `migraties/1541-payroll-gmail.sql:3`, `migraties/1541-payroll-gmail.sql:12`; `payroll/payroll.mjs:225-229` |
| 6 | De kop van het bestand: de periode loopt "sinds 20 nov 2026"; daarvoor de vorige kalendermaand vanaf de 10e | `VANAF = '2026-11'` en `periodeVan` geven ook voor de maand november 2026 de periode 17 oktober tot en met 16 november; de oude regel bestaat niet meer in de code | `payroll/payroll.mjs:8-9`; `payroll/payroll.mjs:26`, `payroll/payroll.mjs:48`, `payroll/payroll.mjs:307` |

`CLAUDE.md` (Uren naar payroll: periode van de 17e tot en met de 16e) komt op de gelezen punten overeen met de code.
