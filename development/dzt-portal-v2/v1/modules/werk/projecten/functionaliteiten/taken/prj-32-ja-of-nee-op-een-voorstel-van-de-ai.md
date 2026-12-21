# PRJ-32 Ja of Nee op een voorstel van de AI

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per voorstel Ja of Nee. Ja op een taak maakt een stap in die fase (bron `ai`); Ja op een bestelregel of vraag zet hem op de Bestellijst of bij de Open vragen aan de klant. Nee laat hem weg. Een besluit wijzigt niet meer.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:1100`).
- **Wie:** `werk.gebruiken`.
- **Schermen:** Werk, projectpagina, Voorstellen van de AI met per regel Ja en Nee, gegroepeerd in Taken, Bestellijst en Vragen aan de klant (`voorstelKaart`, `werk/scherm.js:4391-4404`, `werk/scherm.js:2246`); de kaarten Bestellijst en Open vragen in de zijbalk (`werk/scherm.js:2261-2262`).
- **Routes, functie of taak:** `POST /api/projectvoorstellen/:id` (`werk/projecten.mjs:1099-1116`).
- **Regels:** `ja` is een boolean; het project is niet afgerond; alleen een voorstel met stand `open` (`werk/projecten.mjs:1101-1105`). Een nieuwe stap krijgt het volgende nummer onder hetzelfde slot, hooguit 999 (`werk/projecten.mjs:1108-1109`). Audit `projectvoorstel.ja` of `projectvoorstel.nee` (`werk/projecten.mjs:1114`). De pagina toont alleen voorstellen met stand `open` en bestel en vraag met stand `ja` (`werk/projecten.mjs:385-386`).
- **Gegevens:** schrijft `projectvoorstel` (`stand`, `besloten_door`, `besloten_op`), `projectstap`, `project.row_version`, `audit_event`.
- **Toets:** `werk/toets.mjs:563`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectvoorstellen/:id'` | `werk/projecten.mjs:1099` |
| `voorstelKaart` | `werk/scherm.js:4391` |
