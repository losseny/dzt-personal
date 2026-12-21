# KPO-23 De volledige systeemdocumentatie als PDF

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per project met apparaten een PDF System documentation: het installatierapport met apparaten, IP, instructies en foto's, altijd de stand van nu.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#docs`, eerste rijen van Documents (`klantportaal/scherm.js:680-686`).
- **Routes, functie of taak:** `GET /api/mijnsysteemdoc/:id` (`klantportaal/routes.mjs:394-402`); `installatieVan` uit `werk/projectdoc.mjs`, `rapportHtml` uit `werk/projectdoc-rapport.mjs` en `maakPdf` uit `factuur_pdf.mjs` (`klantportaal/routes.mjs:23-25`).
- **Regels:** alleen een actief project van deze klant; niet bij alleen offertes (`klantportaal/routes.mjs:396-398`). Punten gaan niet mee (`punten: null`, `klantportaal/routes.mjs:400`). Volgens het commentaar nooit wachtwoorden, logins of de toegang op afstand (`klantportaal/routes.mjs:391-392`); wat `installatieVan` levert is niet in deze module gelezen `[onbekend]`. Bestandsnaam uit de projectnaam, `cache-control: private, no-store` (`klantportaal/routes.mjs:401`).
- **Gegevens:** via `werk/projectdoc.mjs`; leest `project`, `klant`.
- **Toets:** geen eigen kop gevonden in `klantportaal/toets.mjs` `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de route; de inhoud van de PDF `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/mijnsysteemdoc/:id'` | `klantportaal/routes.mjs:394` |
| `sysdocs` | `klantportaal/scherm.js:681` |
