# LRN-12 Een stuk lezen en op Gelezen tikken

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de stagiair opent een stuk (leertekst of opdracht) met kernles, uitleg, schema, toepassing, bronnen en filmpjes. Daarna tikt hij op Gelezen. Heeft het stuk vijf vragen, dan is het "Insturen en gelezen" in één handeling (LRN-14). Begeleider, eigenaar en wie meekijkt zien het stuk met de inleveringen, zonder reflectie-antwoord en eigen vragen.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de eigenaar van het stuk leest en markeert; begeleider en eigenaar lezen (RLS `learning.zicht`, `migraties/961-learning.sql:39-40`, `migraties/961-learning.sql:163-166`).
- **Schermen:** `#stuk/<id>` (`learning.js:544-570`).
- **Routes, functie of taak:** `GET /api/learning/:id` (`learning/routes.mjs:274-284`); `POST /api/learning` met `gelezen` (`learning/routes.mjs:444-455`).
- **Regels:**
  - Een eigen stuk alleen tot `learning.open_tot` (`learning/routes.mjs:221`, `learning/routes.mjs:413`).
  - Voor een ander: de server stuurt geen antwoord, geen eigen vragen en geen herhaling (`learning/routes.mjs:280-282`, `learning/routes.mjs:226`).
  - `gelezen_op` wordt alleen de eerste keer gezet (`coalesce`, `learning/routes.mjs:450`). Een meegegeven reflectie-antwoord tot 4000 tekens wordt bewaard (`learning/routes.mjs:446`, `learning/routes.mjs:451`).
  - Gelezen vinkt de ochtendtaak op het dagplan vanzelf af (LRN-23, `learning/routes.mjs:452`).
  - `POST /api/learning` vraagt precies één handeling per verzoek (`learning/routes.mjs:403-406`) en heeft geen bon (`server.mjs:1116`).
- **Gegevens:** leest `learning.stuk`, `learning.antwoord`, `learning.vraag`, `learning.inlevering`, `learning.stukvragen`; schrijft `learning.stuk.gelezen_op`, `learning.antwoord`, `learning.dagtaak`.
- **Toets:** `learning/toets.mjs:371`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learning/:id'`, `stukVoorZelf`, `eigenStuk` | `learning/routes.mjs:274`, `learning/routes.mjs:220`, `learning/routes.mjs:409` |
| `case 'gelezen'` | `learning/routes.mjs:444` |
| `stukScherm`, `stukLezen` | `learning.js:544`, `learning.js:609` |
