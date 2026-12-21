# KPO-06 Project: acties met houder en de voortgang

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per project de acties voor de klant (open en, ingeklapt, afgesloten) met houder, stand en streefdatum, een filter Mine als er acties op naam van de klant staan; het paneel Progress met de items uit de werklijst van DZT.
- **Stand in v1:** aan, achter de flag `klantportaal`; Progress ook achter de flag `voortgang` (`klantportaal/routes.mjs:365`).
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#project` (`klantportaal/scherm.js:292-312`), `voortgangPaneel` (`klantportaal/scherm.js:319-330`).
- **Routes, functie of taak:** `GET /api/mijn`, deel punten en voortgang (`klantportaal/routes.mjs:316-323`, `klantportaal/routes.mjs:365-368`).
- **Regels:** alleen projecttaken met een `bespreek_tekst`; daarvan gaat alleen die tekst mee met stand, streefdatum en afrond-datum, nooit titel, omschrijving, wie het oppakt of inkoop (`klantportaal/routes.mjs:311-318`, `klantportaal/routes.mjs:321-323`). De fases bepalen alleen de volgorde (`klantportaal/routes.mjs:313`, `klantportaal/routes.mjs:318`). Stand voor de klant: open, in_progress, waiting of done (`klantportaal/routes.mjs:107-109`). Houder: een klantaccount uit `projectstap.klant_houder`, anders "DZT"; "You" als het de lezer zelf is (`klantportaal/routes.mjs:317`, `klantportaal/routes.mjs:322`, `klantportaal/scherm.js:170`). Van de voortgang gaan sleutel, groep, naam, stand, diagnose, actie en onderdelen mee, nooit de notitie (`klantportaal/routes.mjs:363-368`). Het percentage done rekent zonder de items op N/A (`klantportaal/scherm.js:321-323`).
- **Gegevens:** leest `projectstap`, `projectfase`, `gebruiker`, `projectstap_opmerking` (`voor_klant`); voortgang via `rijenVan` uit `voortgang/routes.mjs` (`klantportaal/routes.mjs:27`).
- **Toets:** `klantportaal/toets.mjs:111` (het project v3: wat wel en niet meegaat).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `puntStand`, `afzender` | `klantportaal/routes.mjs:107`, `klantportaal/routes.mjs:36` |
| `project`, `voortgangPaneel`, `puntRij` | `klantportaal/scherm.js:292`, `:319`, `:172` |
