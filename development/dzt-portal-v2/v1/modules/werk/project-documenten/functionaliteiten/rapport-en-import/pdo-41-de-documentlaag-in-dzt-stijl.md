# PDO-41 De documentlaag in DZT-stijl

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één opbouw voor PDF-documenten in de huisstijl: briefhoofd met logo, voorblad met soort, project en klant, secties, tellers als tegels, badges en een voet. Andere modules gebruiken hem voor hun eigen documenten.
- **Stand in v1:** aan; puur, zonder route (`werk/projectdoc-rapport.mjs:35-82`). `[gecontroleerd]`.
- **Wie:** niet van toepassing.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `documentHtml` (`werk/projectdoc-rapport.mjs:40`), `tellers` (`werk/projectdoc-rapport.mjs:30`), `badge` (`werk/projectdoc-rapport.mjs:33`), `esc` (`werk/projectdoc-rapport.mjs:12`), `apparatenSub` (`werk/projectdoc-rapport.mjs:86`).
- **Regels:** de CSS komt uit `care/rapport.css` (`werk/projectdoc-rapport.mjs:11`), de letters en het logo uit `factuur_pdf.mjs` (`werk/projectdoc-rapport.mjs:9`, `werk/projectdoc-rapport.mjs:42`, `werk/projectdoc-rapport.mjs:73`). A4 met marges van 14 mm (`werk/projectdoc-rapport.mjs:70`). De taal `nl` of `en` bepaalt "vertrouwelijk" of "confidential" (`werk/projectdoc-rapport.mjs:75`, `werk/projectdoc-rapport.mjs:80`). Gebruikt door `oplevering/oplevering.mjs:31`, `pakbon/pakbon.mjs:23`, `inkooporder/inkooporder.mjs:22`, `voortgang/voortgang.mjs:10`, `klantportaal/routes.mjs:24`; `esc` ook door `huisstijl/document.mjs:15` en `huisstijl/mail.mjs:11`.
- **Gegevens:** geen.
- **Toets:** `werk/toets-projectdoc.mjs:119` (via het rapport); de andere gebruikers hebben eigen toetsen, niet nagegaan.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentHtml`, `tellers`, `badge`, `esc` | `werk/projectdoc-rapport.mjs:40`, `werk/projectdoc-rapport.mjs:30`, `werk/projectdoc-rapport.mjs:33`, `werk/projectdoc-rapport.mjs:12` |
