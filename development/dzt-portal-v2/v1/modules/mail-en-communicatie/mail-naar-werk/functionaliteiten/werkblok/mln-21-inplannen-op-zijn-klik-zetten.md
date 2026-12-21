# MLN-21 Inplannen op zijn klik: het werkblok zetten

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker zet het gekozen werkblok in zijn agenda; het systeem leest de agenda vers, controleert of het slot nog vrij is, zet het blok en leest het terug.
- **Stand in v1:** aan; zijn klik is het bevel, geen beleid (`mail/planblok.mjs:436-440`). `[gecontroleerd]`.
- **Wie:** een actieve gebruiker met toestemming voor zijn agenda, anders 409 `geen_toestemming` (`mail/planblok.mjs:505`); bij een gesprek alleen als editor (`mail/planblok.mjs:506`).
- **Schermen:** de werklijst, Zet in agenda (MLK-40); Groei voor een leerstuk (`server.mjs:1011`).
- **Routes, functie of taak:** `POST /api/v1/werkblok` (`mail/routes.mjs:664-666`); `zetWerkblok` (`mail/planblok.mjs:499-547`); ook vanuit de taak `reiskosten` (`server.mjs:1930`).
- **Regels:**
  - Tijd: geldig, 15 tot 240 minuten, op vijf minuten, binnen één dag; anders 400 (`mail/planblok.mjs:501-504`).
  - De markering is `mailactie:planblok:` plus de zaak en een hash van de sleutel van het verzoek: elke klik een eigen markering (`mail/planblok.mjs:439-440`, `mail/planblok.mjs:507`).
  - Agenda niet volledig gelezen: 409; een klant-, trainings- of reisdag: 409 `dag_dicht`; slot bezet: 409 `slot_bezet` (`mail/planblok.mjs:508-512`).
  - Bij een gesprek: één blok per gesprek in `mail_actie`; een schaduwslot of een eerder ongedaan, overgeslagen of mislukt blok wordt dit blok; een blok op een voorbije dag telt niet meer; anders 409 `al_gepland` of `bezig` (`mail/planblok.mjs:516-529`).
  - Na het zetten: `gedaan` met het agenda-id; een fout: `mislukt` en 409 of 503; niet teruggelezen: `onbekend` en 503 (`mail/planblok.mjs:533-543`).
  - De omschrijving zegt "gezet op jouw klik" en "door jou gekozen" (`mail/planblok.mjs:531-532`).
  - De route is idempotent per sleutel via `once` in een transactie (`mail/routes.mjs:664-666`).
- **Gegevens:** schrijft `mail_actie`; leest wat MLN-20 leest.
- **Toets:** `mail/toets.mjs:2531-2584`, `mail/toets.mjs:2599-2640`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetWerkblok` | `mail/planblok.mjs:499` |
| De route | `mail/routes.mjs:664` |
