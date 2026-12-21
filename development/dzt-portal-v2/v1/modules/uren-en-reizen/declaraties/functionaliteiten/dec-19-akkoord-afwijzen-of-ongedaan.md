# DEC-19 Akkoord geven, afwijzen of ongedaan maken

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar geeft een bon akkoord, wijst hem af of zet een besluit terug op wacht.
- **Stand in v1:** aan, alleen voor de eigenaar (`declaraties/bundel.mjs:224`).
- **Wie:** de eigenaar, zoals in DEC-18.
- **Schermen:** de knoppen in Bonnen: akkoord (`ritten/schermen.js:152-156`, `ritten/schermen.js:162-163`).
- **Routes, functie of taak:** `POST /api/bonakkoord/:id` met `besluit` (`declaraties/bundel.mjs:223-234`).
- **Regels:**
  - `besluit` is `akkoord`, `afgewezen` of `ongedaan` (`declaraties/bundel.mjs:225`).
  - Alleen een bon met een besluit; anders 404 (`declaraties/bundel.mjs:227`).
  - Niet als de bon in een bundel buiten de schaduw zit: 409 (`declaraties/bundel.mjs:228`).
  - Ongedaan zet de stand op `wacht` en kan niet als hij al op `wacht` staat (`declaraties/bundel.mjs:229-230`).
  - De route staat geen overgang uit; ook een `akkoord` kan `afgewezen` worden en andersom (`declaraties/bundel.mjs:229-231`). Het scherm biedt dat niet direct aan (`ritten/schermen.js:162-163`).
  - Bewaart wie en wanneer (`declaraties/bundel.mjs:231`); logboek `declaratie.akkoord_akkoord`, `declaratie.akkoord_afgewezen` of `declaratie.akkoord_ongedaan` met van en naar (`declaraties/bundel.mjs:232`).
  - Een afgewezen bon telt niet in de bundel (`declaraties/bundel.mjs:86`) en niet bij doorbelasten (`declaraties.mjs:51`).
  - Een antwoord op de dagmail telt niet als akkoord (`declaraties/bundel.mjs:140`).
- **Gegevens:** schrijft `declaratie.akkoord`, `akkoord_door`, `akkoord_op`, `audit_event`; leest `declaratie_bundel`.
- **Toets:** `declaraties/toets.mjs:93-105`, `declaraties/toets.mjs:117`, `declaraties/toets.mjs:137`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/bonakkoord/:id` | `declaraties/bundel.mjs:223-234` |
| `besluit` in het scherm | `ritten/schermen.js:152` |
