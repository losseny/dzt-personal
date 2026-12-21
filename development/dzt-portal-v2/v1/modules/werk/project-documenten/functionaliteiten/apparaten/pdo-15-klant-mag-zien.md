# PDO-15 Klant mag zien

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een login aanmerken zodat de klant hem in Mijn DZT ziet; het wachtwoord krijgt de klant daar pas na een code.
- **Stand in v1:** aan (`werk/projectdoc.mjs:372-381`). Wat Mijn DZT ermee doet, hoort bij de module van het klantportaal. `[gecontroleerd]`.
- **Wie:** de eigenaar, of de projectleider van dit project met `werk.gebruiken`; niet het agent-account (`werk/projectdoc.mjs:376-377`). Anderen zien alleen een label als hij aan staat (`werk/scherm.js:2663`).
- **Schermen:** Werk: schakelaar "Klant mag zien" bij een regel met login of wachtwoord, bij Inloggen op afstand en in het paneel Netwerk van het profiel (`werk/scherm.js:2661-2670`, `werk/scherm.js:2611`, `werk/scherm.js:3109`).
- **Routes, functie of taak:** `POST /api/projectdocrij/:id/voorklant` (`werk/projectdoc.mjs:372`).
- **Regels:** `voor_klant` true of false (`werk/projectdoc.mjs:375`); 403 voor ieder ander (`werk/projectdoc.mjs:377`). Audit `projectdoc.voorklant` (`werk/projectdoc.mjs:379`). Geen wachtrij zonder verbinding (`werk/projectdoc.mjs:370`, `werk/offline.js:29-36`). Het scherm toont de schakelaar alleen als de server `mag_voor_klant` geeft (`werk/projectdoc.mjs:263-264`, `werk/scherm.js:2663`).
- **Gegevens:** schrijft `projectdoc.voor_klant`; leest `project.leider_id`.
- **Toets:** `werk/toets-projectdoc.mjs:550-563`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectdocrij/:id/voorklant'`, `voorKlant` | `werk/projectdoc.mjs:372`, `werk/scherm.js:2661` |
