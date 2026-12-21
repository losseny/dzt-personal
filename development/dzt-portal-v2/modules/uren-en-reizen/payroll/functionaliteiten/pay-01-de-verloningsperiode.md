# PAY-01 De verloningsperiode van de 17e tot en met de 16e

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem bepaalt voor welke verloningsmaand een voorstel hoort en over welke dagen het telt: van de 17e van de vorige
  maand tot en met de 16e van de verloningsmaand.
- **Stand in v1:** aan (`payroll/payroll.mjs:43-48`).
- **Wie:** geen gebruiker; de taak `payroll` en de functie `naarGmail` gebruiken het.
- **Schermen:** geen scherm. De periode staat als tekst in de onderwerpen, de mails en de PDF's ("17 oktober t/m 16 november 2026")
  (`payroll/payroll.mjs:56`).
- **Routes, functie of taak:** functies `teMaken`, `periodeVan`, `periodeNaam`, `maandNaam` (`payroll/payroll.mjs:43-56`); geen route.
- **Regels:**
  - De sleutel `maand` is de verloningsmaand (`YYYY-MM`), de maand waarin de 16e valt (`payroll/payroll.mjs:38-39`).
  - Vanaf de 17e hoort bij vandaag de lopende maand, daarvoor nog de vorige maand, zodat de ronde na een storing kan inhalen
    (`payroll/payroll.mjs:40-44`).
  - Vóór de eerste maand `VANAF = '2026-11'` geeft `teMaken` `null` en gebeurt er niets (`payroll/payroll.mjs:26`,
    `payroll/payroll.mjs:45`).
  - De eerste dag is de 17e van de maand ervoor (`periodeVan`, `payroll/payroll.mjs:48`); de queries tellen vanaf die dag tot een
    maand later, dus tot en met de 16e (`MAAND_SQL`, `payroll/payroll.mjs:158`).
  - Vandaag wordt bepaald in de tijdzone `Europe/Amsterdam` (`payroll/payroll.mjs:162`, `payroll/payroll.mjs:244`).
  - Over de jaarwissel staan beide jaren in de naam (`payroll/payroll.mjs:55-56`).
  - De maand is in de tabellen gekeurd als `^20\d{2}-(0[1-9]|1[0-2])$` (`migraties/1171-payroll.sql:3`,
    `migraties/1172-payroll-overzicht.sql:6`).
- **Gegevens:** geen; het is rekenwerk op een datum.
- **Toets:** `payroll/payroll.mjs:302-309` (`teMaken`, `periodeVan`, `periodeNaam`, ook over de jaarwissel).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `teMaken`, `periodeVan`, `vorige`, `MAAND_SQL` | `payroll/payroll.mjs:43`, `payroll/payroll.mjs:48`, `payroll/payroll.mjs:36`, `payroll/payroll.mjs:158` |
| Hergebruik door de declaratiebundel | `declaraties/bundel.mjs:22` |
