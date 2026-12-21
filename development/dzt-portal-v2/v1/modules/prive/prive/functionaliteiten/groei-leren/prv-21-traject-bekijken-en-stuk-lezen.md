# PRV-21 Leren: het traject bekijken en een stuk lezen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een dagelijks leertraject: elke werkdag één stuk. Het overzicht geeft het stuk van vandaag met de eerdere vragen erover, de
  herhaalvragen die aan de beurt zijn, hoeveel stukken klaarstaan, de voortgang per pijler en leerlijn, de route per maand en week, het
  leerboekje (gelezen stukken) en de eigen boeken. Eén stuk is ook los te lezen.
- **Stand in v1:** achter de flags `cc.groei` en `groei.leren` (beide false, `migraties/605-groei.sql:74`, `migraties/607-groei-leren.sql:76`);
  uit = 404 (`groei/leren.mjs:516`). Het scherm staat niet meer in Groei: Command stuurt door naar Learning (`app.js:9663-9670`).
- **Wie:** de eigenaar.
- **Schermen:** Learning, de CEO-route (`learning.js:860-950`, module Learning; leest via `GET /api/learningceo`, `server.mjs:1015-1035`);
  in Command alleen de kaart Leren vandaag met een link (PRV-26).
- **Routes, functie of taak:** `GET /api/leren` (`groei/leren.mjs:568`) met `overzicht` (`groei/leren.mjs:530-566`); `GET /api/leren/:id`
  (`groei/leren.mjs:571-581`).
- **Regels:**
  - Het stuk van vandaag is het oudste ongelezen stuk tot en met vandaag, zodat de volgorde blijft (`groei/leren.mjs:527-528`).
  - Een stuk met een dag na vandaag is niet te lezen: 404 (`groei/leren.mjs:574-575`).
  - De herhaalvragen volgen `herhaalVoor` (3 en 14 dagen na het lezen) uit de gedeelde leermotor (`groei/leren.mjs:14`,
    `groei/leren.mjs:552`, module Learning).
  - Lezen in een alleen-lezen-transactie met de context `groei.owner_id` (`groei/leren.mjs:517-521`).
- **Gegevens:** leest `personal_groei.leer_stuk`, `leer_herhaal`, `leer_boek`, `leer_vraag`.
- **Toets:** `groei/toets.mjs:352`, `groei/toets.mjs:393`.
- **Zekerheid:** `[gecontroleerd]` voor de routes; het scherm in Learning is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakLerenRoutes`, `overzicht`, `vandaagStuk` | `groei/leren.mjs:514`, `530`, `528` |
| `'GET /api/leren'`, `'GET /api/leren/:id'` | `groei/leren.mjs:568`, `571` |
| doorsturen naar Learning | `app.js:9666-9670` |
