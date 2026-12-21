# LRN-17 Inleveren bij een opdracht

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een opdracht levert de stagiair tekst (ook ingesproken), een https-link en of één foto in. Een nieuwe poging is een nieuwe inlevering. De foto is apart op te halen voor wie de inlevering mag zien.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de stagiair bij zijn eigen stuk (RLS `inleveren`, `migraties/961-learning.sql:170`); lezen: hijzelf, zijn begeleider, de eigenaar (`migraties/961-learning.sql:169`).
- **Schermen:** `#stuk/<id>`, kaart Inleveren (`learning.js:631-650`); de foto in een inleveringsrij (`learning.js:628`).
- **Routes, functie of taak:** `POST /api/learning` met `inleveren` (`learning/routes.mjs:490-514`); `GET /api/learningfoto/:id` (`learning/routes.mjs:327-333`).
- **Regels:**
  - Een sleutel (uuid) van het toestel: dezelfde sleutel is één inlevering; bij een ander stuk 409 (`learning/routes.mjs:493-495`, `learning.js:641`).
  - Alleen bij een opdracht; tekst hooguit 8000 tekens; link alleen `https://`, hooguit 500 tekens; foto jpeg, png of webp, hooguit 4 MB, gecontroleerd op de eerste bytes; minstens één van de drie (`learning/routes.mjs:497-509`).
  - De schil verkleint een foto tot hooguit 1600 px als JPEG (`learning.js:652-665`). De server neemt op `/api/learning` hooguit 6 MB aan (`server.mjs:1621`).
  - Inleveren vinkt de ochtendtaak vanzelf af (`learning/routes.mjs:512`).
  - Een trigger zet een regel in de inbox van de begeleider (`migraties/1105-inbox-breed.sql:34-46`).
- **Gegevens:** schrijft `learning.inlevering`, `learning.dagtaak`, via de trigger `inbox` (module Zoeken en inbox).
- **Toets:** `learning/toets.mjs:474` (inleveren en beoordelen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'inleveren'`, `FOTO` | `learning/routes.mjs:490`, `learning/routes.mjs:31` |
| `'GET /api/learningfoto/:id'` | `learning/routes.mjs:327` |
| `inleverBlok`, `verklein`, `inleveringRij` | `learning.js:631`, `learning.js:652`, `learning.js:625` |
| `learning.inlevering_inbox` | `migraties/1105-inbox-breed.sql:34` |
