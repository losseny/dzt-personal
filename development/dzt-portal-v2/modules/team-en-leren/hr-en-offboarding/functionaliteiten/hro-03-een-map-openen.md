# HRO-03 Een map openen

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar opent de map van één medewerker: de gegevens bovenaan, de stand op één regel, de harde cijfers (HRO-10) en de items per map met een knop per map. Weggehaalde items kunnen erbij worden getoond.
- **Stand in v1:** aan (`hr/routes.mjs:77-85`).
- **Wie:** alleen de eigenaar.
- **Schermen:** portaal `/#hr/<id>` (`hrMap`, `portaal/portaal.js:2649-2755`; router `portaal/portaal.js:2798`).
- **Routes, functie of taak:** `GET /api/hr/:id`, met `?weg=1` ook de weggehaalde items (`hr/routes.mjs:77`).
- **Regels:**
  - Een onbekende map geeft 404 (`hr/routes.mjs:80`).
  - De items komen zonder de inhoud van het bestand, alleen naam, type en grootte (`hr/routes.mjs:24-25`).
  - Volgorde: per map, open voor klaar en vervallen, dan op deadline of datum, nieuwste eerst (`hr/routes.mjs:81-82`).
  - Het scherm onthoudt de laatst gekozen map in `sessionStorage` (`hr-map`) en begint anders bij Dossier (`portaal/portaal.js:2650-2652`, `portaal/portaal.js:2658`).
  - De knoppen per map tonen het aantal items en bij Leerdoelen, Afspraken, Gesprekken en Acties ook het aantal open (`portaal/portaal.js:2729-2734`).
  - De kop toont soort, "Uit dienst", functie, e-mail, start, eind en de rol van het account of "geen account" (`portaal/portaal.js:2737-2745`).
  - Een item toont status, titel, categorie, een label Claude als `bron` `claude` is, "Weggehaald", datum, deadline en bijlage (`portaal/portaal.js:2716-2721`).
- **Gegevens:** leest `hr_medewerker`, `gebruiker` (rol van het account), `hr_item`; de cijfers lezen de bronnen van HRO-10.
- **Toets:** `hr/toets.mjs:128-129` (weggehaald en `?weg=1`), `hr/toets.mjs:139-147` (stand en cijfers in de map).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/hr/:id'`, `ITEM`, `hrMap`, `regel` | `hr/routes.mjs:77`, `hr/routes.mjs:24`, `portaal/portaal.js:2649`, `portaal/portaal.js:2716` |
