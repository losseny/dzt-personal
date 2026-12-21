# PRJ-37 Overzicht voor de klant kopiëren

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de open punten met een tekst voor de klant, per actiehouder, als Engelse tekst naar het klembord, om zelf te mailen. Nooit de interne titel, omschrijving of wie van DZT het oppakt.
- **Stand in v1:** aan; alleen in het scherm.
- **Wie:** het team (niet de partner: de knop staat in het deel dat een partner niet krijgt, `werk/scherm.js:2214`).
- **Schermen:** Werk, projectpagina, Meer, knop Overzicht voor de klant (`werk/scherm.js:2217-2221`).
- **Routes, functie of taak:** geen route; `klantOverzicht` (`werk/scherm.js:200-214`).
- **Regels:** alleen open taken met `bespreek_tekst` (`werk/scherm.js:208`). De houder is het klantaccount uit `klant_houder`, anders een naam zonder account, anders "DZT"; DZT achteraan (`werk/scherm.js:206`, `werk/scherm.js:210`). Met een datum "by …" als de taak een deadline heeft (`werk/scherm.js:212`). Geen punten: een melding (`werk/scherm.js:2219`).
- **Gegevens:** geen; werkt op de gegevens van de projectpagina.
- **Toets:** `werk/toets-klantoverzicht.mjs` (in de keten, `package.json:18`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantOverzicht` | `werk/scherm.js:204` |
