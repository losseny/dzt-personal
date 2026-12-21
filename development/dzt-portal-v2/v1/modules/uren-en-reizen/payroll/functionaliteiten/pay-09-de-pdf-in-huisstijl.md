# PAY-09 De PDF in huisstijl

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** beide PDF's worden als HTML opgebouwd met een vaste kop (logo, bedrijfsnaam, titel en ondertitel), tabellen in dezelfde
  opmaak en A4-paginaopmaak. Daarna wordt de HTML omgezet naar PDF.
- **Stand in v1:** aan (`payroll/payroll.mjs:101-119`).
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `STIJL`, `kop`, `tabel`, `esc` (`payroll/payroll.mjs:57`, `payroll/payroll.mjs:101-119`); de omzetting is
  `maakPdf` uit `factuur_pdf.mjs`, meegegeven door de server (`payroll/payroll.mjs:160`, `server.mjs:2034`, `factuur_pdf.mjs:125`).
- **Regels:**
  - Lettertype en logo komen uit `factuur_pdf.mjs` (`POPPINS`, `ASSETS`) (`payroll/payroll.mjs:20`, `payroll/payroll.mjs:101`,
    `payroll/payroll.mjs:115`).
  - Alle tekst uit de database gaat door `esc` (`payroll/payroll.mjs:57`).
  - Een lege tabel wordt "Geen." (`payroll/payroll.mjs:117-119`).
  - `kop`, `tabel`, `esc`, `maandNaam`, `periodeNaam`, `periodeVan` en `teMaken` worden ook gebruikt door de declaratiebundel
    (`declaraties/bundel.mjs:22`).
- **Gegevens:** geen.
- **Toets:** `payroll/payroll.mjs:330` (escapen).
- **Zekerheid:** `[gecontroleerd]`; `maakPdf` zelf is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `STIJL`, `kop`, `tabel`, `esc` | `payroll/payroll.mjs:101`, `payroll/payroll.mjs:114`, `payroll/payroll.mjs:117`, `payroll/payroll.mjs:57` |
| `maakPdf` | `factuur_pdf.mjs:125` |
