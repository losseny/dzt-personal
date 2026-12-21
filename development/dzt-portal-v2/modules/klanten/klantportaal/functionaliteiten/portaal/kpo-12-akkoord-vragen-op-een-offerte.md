# KPO-12 Akkoord vragen op een offerte zonder webpagina

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een uitgegeven versie zonder webpagina geeft de klant zijn akkoord met een optioneel PO-nummer en opmerking. Dat wordt een ticket op naam van de eigenaar; de offerte zelf verandert niet.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** alleen rol `klant` (`klantportaal/routes.mjs:468`).
- **Schermen:** `/mijn#quotes`, knop Approve en formulier `akkoordVorm` (`klantportaal/scherm.js:440-456`, `klantportaal/scherm.js:467-468`).
- **Routes, functie of taak:** `POST /api/mijnakkoord` (`klantportaal/routes.mjs:466-489`).
- **Regels:** PO hooguit 60 tekens, opmerking hooguit 2000 (`klantportaal/routes.mjs:471-474`). Alleen een versie van deze klant op `uitgegeven` (`klantportaal/routes.mjs:475-478`). Heeft de versie een lopende webpagina, dan 409: het akkoord gaat dan op die pagina (`klantportaal/routes.mjs:480-481`). Eén ticket per versie via `bronRef = akkoord:<versie>`, prioriteit 3, bron `klant` (`klantportaal/routes.mjs:484-486`); een tweede keer geeft het bestaande ticket terug met `bestond` (`klantportaal/routes.mjs:487-488`). Audit `klantportaal.akkoord` alleen bij een nieuw ticket (`klantportaal/routes.mjs:487`). De knop verdwijnt zodra er een ticket "Quote approval" voor die versie is (`klantportaal/scherm.js:462`, `klantportaal/scherm.js:467`).
- **Gegevens:** leest `offerte_versie`, `offerte`, `offerte_web`, `gebruiker`; schrijft `werkitem`, `audit_event`.
- **Toets:** `klantportaal/toets.mjs:296`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/mijnakkoord'` | `klantportaal/routes.mjs:466` |
| `akkoordVorm`, `akkoordGestuurd` | `klantportaal/scherm.js:440`, `klantportaal/scherm.js:216` |
