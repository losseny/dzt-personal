# CMD-37 Afronden en vertrekken

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een afspraak op locatie toont de kaart "Training klaar" of "Afspraak klaar" met parkeren, de QR's, de deelnemers, waar
  je heen gaat, Ik vertrek en Gebruik mijn locatie, Uren en Notities. Na Ik vertrek, of als de locatie zegt dat je weg bent, wordt het
  moment onderweg.
- **Stand in v1:** aan.
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de momentkaart (`jedag.js:483-500`).
- **Routes, functie of taak:** `naAfronden` (`jedag.js:237-239`); `vertrek`, `plekCheck`, `plekMagNu`, `vertrekNu` (`app.js:7037-7042`,
  `app.js:7085-7121`); `POST /api/afstand` (module vandaag-en-dag, `app.js:7115`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-64](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-64-vertrek-naar-huis-en-flitsmeister.md) en [VND-63](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-63-het-dagplan-en-de-regels-op-locatie.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Ik vertrek wordt per reisblok onthouden in `localStorage` `dzt-vertrek`, hooguit tien (`app.js:7085-7090`).
  - In de auto telt als Ik vertrek (`app.js:7588-7590`, `jedag.js:238-239`).
  - De positie alleen met toestemming die er al is, of na de tik op Gebruik mijn locatie; één keer bij openen en daarna hooguit elke
    minuut (`verversMs('afstand')`), alleen zichtbaar, alleen als vraag naar de server; nergens bewaard (`app.js:7077-7084`,
    `app.js:7103-7121`, `jedag.js:787-790`).
  - De stand `weg` zet het vertrek en de grote knop Flitsmeister ([CMD-41](cmd-41-flitsmeister-bij-vertrek.md), `app.js:7117`).
  - Parkeren loopt nog zolang de uitrijtijd uit de check niet voorbij is (`jedag.js:233-235`).
- **Gegevens:** `localStorage` `dzt-vertrek`, `dzt-rit-volgen`.
- **Toets:** `vandaag/toets-moment.mjs` `[onbekend]` welke blokken precies.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `afgelopen`, `naAfronden` | `jedag.js:227-239` |
| Afronden in `opening` | `jedag.js:486-500` |
| `vertrekNu`, `vertrek`, `plek`, `plekCheck` | `app.js:7037-7121` |
