# RGL-20 Het scherm Ketens

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een scherm met per zakelijke keten een kaart in de kleur van de keten: naam, reden, klare stappen van het totaal, de volgende stap met knoppen, deadlines, alle stappen ingeklapt en een link naar de pagina in Notion. Ketens van één stap op een mailgesprek staan apart en ingeklapt als Losse stappen uit de mail.
- **Stand in v1:** doorgestuurd. Op het portaal stuurt `#ketens` door naar `/` (`app.js:117`, `app.js:115`, `app.js:389-390`); op `app.dztechnologies.dev` gaat de eigenaar naar het portaal (`app.js:128-143`). Het scherm bestaat nog (`app.js:368`, `app.js:8508`) en staat in het menu Alles (`app.js:535`). `[gecontroleerd]`.
- **Wie:** de eigenaar (de route, RGL-18).
- **Schermen:** Command `#ketens` (`toonKetens`, `app.js:8508-8535`).
- **Routes, functie of taak:** `GET /api/ketens`; de knoppen gebruiken `POST /api/ketens` en `GET /api/ketenplan` (RGL-21 tot en met RGL-26).
- **Regels:**
  - Knop Plan dit alleen bij soort `plannen` (`app.js:8515`).
  - Afvinken alleen met `schrijven` en status `Huidige stap` of `Te bevestigen` (`app.js:8517`); Maak huidig alleen met `schrijven` en status `Open` of `Wacht` (`app.js:8518`); Keten afronden alleen zonder open stap, met `schrijven` en minstens één stap (`app.js:8519-8520`).
  - Een losse stap uit de mail: hooguit één stap en een Gmail-gesprek bij de volgende stap (`app.js:8529`).
  - Niet gelezen: de melding dat Notion nu niet gelezen is (`app.js:8532`).
  - De kleuren: `KETEN_KLEUR` (`app.js:6503`).
- **Gegevens:** geen tabel.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonKetens` | `app.js:8508` |
| De doorsturing | `app.js:117`, `app.js:389-390` |
