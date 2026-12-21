# VND-33 Een concept voor de aanwezigheidslijst

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** ontbreekt de aanwezigheidslijst, dan zet de code op de klik van de eigenaar een antwoordconcept in Gmail aan wie de toegang of het parkeren regelde. Versturen doet de eigenaar zelf.
- **Stand in v1:** aan (`dag/routes.mjs:1152-1175`).
- **Wie:** alleen de eigenaar.
- **Schermen:** de knop op het startscherm (`app.js:7303`).
- **Routes, functie of taak:** `POST /api/voorbereiding { dag, bron }` (`dag/routes.mjs:1152`); de tekst `lijstVraag` (`dag/voorbereiding.mjs:263`).
- **Regels:**
  - Alleen het voorstel uit de laatste check; anders 409 (`dag/routes.mjs:1155-1156`).
  - Staat er al een concept in dat gesprek, dan geen tweede (`dag/routes.mjs:1157-1158`).
  - Reply, vaste tekst, naar Gmail en teruglezen via de concept-routes van DZT Mail; een vaste sleutel per dag en bron (`dag/routes.mjs:1159-1170`).
  - Nooit versturen (`dag/routes.mjs:1150`).
- **Gegevens:** leest `mail_drafts`, `mail_messages`; schrijft via DZT Mail.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/voorbereiding`, `lijstVraag` | `dag/routes.mjs:1152`, `dag/voorbereiding.mjs:263` |
