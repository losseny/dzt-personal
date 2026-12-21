# VND-67 Spraak verbeteren

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na de spraakherkenning van de browser zet de app vakwoorden, namen en klantnamen terug in hun vaste vorm, zonder model. Ook "notities dubbele punt" vooraan wordt "notities: ".
- **Stand in v1:** aan in `jedag.js`; gebruikt door de microfoon van het Kantoor en het gesprek (`kantoorMicrofoon`, module kantoor-motor, `app.js:9978-9990`, `app.js:10009`). `[gecontroleerd]`
- **Wie:** wie de microfoon gebruikt.
- **Schermen:** waar `kantoorMicrofoon` staat (module kantoor-motor).
- **Routes, functie of taak:** `SPRAAK_VAST`, `klank`, `afstand`, `spraakTermen`, `spraakCorrigeer` (`jedag.js:800-852`); de klantnamen komen uit `GET /api/klanten`, alleen de actieve (`app.js:9980-9984`).
- **Regels:**
  - Puur, geen model (`jedag.js:802`).
  - Een vaste lijst van termen met namen van collega's en klanten (`jedag.js:807-808`; namen niet overgenomen), plus de klantnamen zonder B.V. of N.V. (vanaf 3 tekens) en hun beginletters vanaf 3 letters, nooit DZT (`jedag.js:823-828`).
  - Per term een klanksleutel: Nederlandse uitspraak grof gelijkgetrokken (`jedag.js:809-812`).
  - Eerst exact (langste stuk eerst), dan pas met afstand 1: een los woord met afstand 1 pas vanaf 8 tekens, twee tot vier woorden samen vanaf 6 (`jedag.js:802-805`, `jedag.js:833-834`, `jedag.js:837-838`).
  - Alleen woorden met spaties ertussen tellen samen (`jedag.js:840`). Een vage match over meer woorden telt niet als de term er zonder het eerste of laatste woord al precies staat (`jedag.js:842-843`).
  - Gespelde letters mogen het verkeerd gehoorde woord ervoor meenemen als dat erop lijkt (`jedag.js:844-847`).
  - Gewone woorden blijven staan (`jedag.js:805`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:1505-1524`.
- **Zekerheid:** `[gecontroleerd]`; `jedag.js` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SPRAAK_VAST`, `klank`, `afstand` | `jedag.js:807-822` |
| `spraakTermen`, `spraakCorrigeer` | `jedag.js:824-852` |
| Gebruik | `app.js:10009` |
