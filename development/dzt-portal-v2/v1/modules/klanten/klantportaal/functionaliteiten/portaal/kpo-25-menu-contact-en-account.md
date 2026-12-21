# KPO-25 Menu, contact en het account in het portaal

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de schil van Mijn DZT: een menu rechts op een groot scherm en een tabbalk met Menu en lade op de telefoon, de klantnaam en projecten, DZT support met telefoon en e-mail, de vaste engineer; onderaan Your account met Sign-in settings en Sign out.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** wie het portaal ziet; Your account alleen op een host die met `mijn.` begint (`klantportaal/login.js:36-37`).
- **Schermen:** `/mijn` (`klantportaal/scherm.js:75-99`, `klantportaal/mijn.html:160-166`).
- **Routes, functie of taak:** geen eigen route; `menu` (`klantportaal/scherm.js:75`); `window.mijnAccount` (`klantportaal/login.js:37`).
- **Regels:** een pagina zonder inhoud staat niet in het menu (`klantportaal/scherm.js:59-71`, `klantportaal/scherm.js:82`). De tabbalk toont Overview, Project, System en Tickets, in de offertefase Quotes, Orders, Maintenance en Create a ticket (`klantportaal/scherm.js:53`, `klantportaal/scherm.js:95`). Telefoon en e-mail komen uit de vaste contactregel van het Care-rapport (`klantportaal/routes.mjs:198`); de engineer uit een lopend Care-contract (`klantportaal/routes.mjs:371`). Gegevens gaan via `h()` en `textContent`, niet via `innerHTML` (`klantportaal/scherm.js:3`). De schil (`h`, `vul`, `toast`, `api`) komt uit `/dzt-schil.js` (`klantportaal/scherm.js:3`, `klantportaal/mijn.html:6`). Sign out wist ook de bewaarde offertepagina's van het toestel (`klantportaal/login.js:15-19`).
- **Gegevens:** geen eigen.
- **Toets:** geen toets gevonden voor het scherm.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `menu`, `VIEWS`, `TABS` | `klantportaal/scherm.js:75`, `:51`, `:53` |
| `mijnAccount`, `uit` | `klantportaal/login.js:37`, `klantportaal/login.js:16` |
