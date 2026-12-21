# CMD-34 Het dagplan en de voorbereiding op locatie

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de ochtend van een kantoor-, klant- of trainingsdag de rest van de dag in gewone zinnen: eerst klein werk, dan elke
  afspraak met één regel context; bij een training of bezoek op locatie de plek, de reistijd, uiterlijk vertrek, krap of botst, wat
  geregeld is (toegang, parkeren, aanwezigheidslijst) en wat mee moet. Met knoppen Navigeer, Toon QR, Toon lijst, Open map en een
  voorstel om iemand om de lijst te vragen.
- **Stand in v1:** aan.
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de momentkaart; Toon QR en Toon lijst openen `#qr` (module vandaag-en-dag); Deelnemers haalt de namen pas op het
  scherm (`deelnemersEl`, `app.js:3526`).
- **Routes, functie of taak:** `dagPlan` (`jedag.js:280-321`), `locatieRegels` (`jedag.js:257-279`), `qrKnoppen` (`jedag.js:212-218`),
  `deelnemersRegel` (`jedag.js:220-221`), `afgelopen` (`jedag.js:227-236`); `POST /api/voorbereiding` op de knop (`app.js:7299-7306`);
  `GET /api/lijst` (`app.js:3514-3521`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-63](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-63-het-dagplan-en-de-regels-op-locatie.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Alleen in de ochtend, of in de gewone stand voor 12:00 zonder afspraak die al begon (`jedag.js:400-403`).
  - Privé, sport en een eigen afspraak nooit met titel; na het laatste werk alleen "daarna privé" (`jedag.js:200`, `jedag.js:295-306`).
  - Krap of botst: een andere afspraak loopt nog, of eindigt minder dan 15 minuten voor uiterlijk vertrek (`jedag.js:262-264`).
  - Navigeer alleen voor vandaag en alleen met een link van de server (nooit het vertrekadres, nooit privé) (`jedag.js:272-273`).
  - QR alleen bij een geregeld punt met een id (`jedag.js:212-213`).
  - Een voorstel "Ja, vraag … (concept)" zet via de server een antwoordconcept in Gmail; versturen doet de gebruiker (`app.js:7285`,
    `app.js:7299-7306`).
  - De afspraak op locatie van eerder vandaag blijft één tik weg (Eerder vandaag) (`jedag.js:649-652`, `app.js:7293`).
- **Gegevens:** geen op het toestel (`/api/dag` niet in de kopie, `app.js:6975-6976`).
- **Toets:** `vandaag/toets-moment.mjs` (dagplan in de opening) `[onbekend]` welke blokken precies.
- **Zekerheid:** `[gecontroleerd]` voor `jedag.js`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ZAKELIJK`, `PUNT`, `BRON`, `vertrekVan`, `qrKnoppen`, `deelnemersRegel`, `afgelopen` | `jedag.js:202-236` |
| `locatieRegels`, `dagPlan` | `jedag.js:257-321` |
| Knop voorbereiding | `app.js:7299-7306` |
