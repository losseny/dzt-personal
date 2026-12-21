# VND-66 De korte opening op Je dag

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een korte versie van de opening per moment ([VND-62](vnd-62-de-opening-per-moment.md)): alleen wat nu loopt, je taak (het eerste voorstel) en de volgende meeting. Sport, onderweg, reis, privé en training houden hun eigen inhoud. De knoppen blijven.
- **Stand in v1:** aan in `jedag.js`; gebruikt door de momentkaart op Je dag (`#dagbeeld`, [VND-27](../je-dag-en-moment/vnd-27-het-scherm-je-dag.md)): `momentKaart` met `kort` (`app.js:3618`, `app.js:3623`, `app.js:3651`). Op het portaal is `#dagbeeld` doorgestuurd (zie VND-27). `[gecontroleerd]`
- **Wie:** wie Je dag opent.
- **Schermen:** `#dagbeeld`.
- **Routes, functie of taak:** `kortOpening` (`jedag.js:682-697`); geen eigen route.
- **Regels:**
  - Bij de momenten sport, onderweg, reis, privé en training blijft de opening zoals hij was (`jedag.js:686`).
  - Alleen zakelijke afspraken (afspraak, training, sales) met een titel tellen (`jedag.js:687`, `jedag.js:202`).
  - "Nu: <titel> tot HH:MM" als er nu een loopt; "Je taak: <titel>" uit het eerste voorstel, met een link naar het gesprek of naar `#vandaag`, anders "Geen taak die nu moet."; "Volgende meeting: HH:MM <titel>" of "Geen meeting meer vandaag." (`jedag.js:688-694`).
  - De kop is alleen het deel vóór " · " (`jedag.js:695`); de tekst om voor te lezen wordt opnieuw gemaakt (`jedag.js:696`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets-moment.mjs:1146-1157` (de korte groet; draait mee met `vandaag/toets.mjs:1583`).
- **Zekerheid:** `[gecontroleerd]`; `jedag.js` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kortOpening` | `jedag.js:685-697` |
| Gebruik | `app.js:3623` |
