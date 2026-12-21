# VND-21 De pagina Mijn taken (/tekst)

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een losse pagina met één kolom: de takenlijst onder elkaar, per regel Klaar, een filter op urgentie, de volgende afspraak en wat er sinds de vorige minuut bijkwam of wegging.
- **Stand in v1:** aan; het dashboard-icoon in de schil opent hem (`dzt-schil.js:1007-1013`). Op het portaal toegestaan (`server.mjs:268`).
- **Wie:** wie de takenlijst mag lezen ([VND-19](vnd-19-de-takenlijst-lezen.md)).
- **Schermen:** `/tekst` en `/tekst.js` (`server.mjs:1233`; `vandaag/tekst.html`, `vandaag/tekst.js`).
- **Routes, functie of taak:** `GET /api/takenlijst`, `POST /api/takenlijst` (`vandaag/tekst.js:17`, `vandaag/tekst.js:34`).
- **Regels:**
  - Ververst elke minuut als de pagina zichtbaar is; meteen bij terugkomst na meer dan een minuut (`vandaag/tekst.js:72-73`).
  - Bij een ticket of dev-item vraagt Klaar eerst wat er gedaan is; leeg = niets (`vandaag/tekst.js:30-31`).
  - Filter op prio (Alles, Urgent, Hoog, Normaal, Laag) en "urgent eerst", bewaard op het toestel in `dzt-tekst-filter` en `dzt-tekst-oprio` (`vandaag/tekst.js:11-14`).
  - Een knop terug naar Home (`vandaag/tekst.js:9`).
- **Gegevens:** `localStorage` op het toestel.
- **Toets:** geen toets van de pagina gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laad`, `klaar`, `teken` | `vandaag/tekst.js:15`, `vandaag/tekst.js:28`, `vandaag/tekst.js:48` |
