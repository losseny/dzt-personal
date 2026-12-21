# RIT-26 Boekingen samenvoegen tot een reis

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** boekingen van dezelfde persoon die elkaar raken (een dag ertussen mag) worden één reis, met de plaatsen en een project als dat voor een plaats bekend is. Twee hotels op dezelfde nachten in een andere plaats zijn twee reizen.
- **Stand in v1:** zoals RIT-25: in `schaduw` en `aan` (`reiskosten.mjs:76-77`, `reiskosten.mjs:105-119`).
- **Wie:** geen gebruiker; de taak `reiskosten`.
- **Schermen:** geen eigen scherm; de reizen staan in de tab Reiskosten van een project (RIT-29).
- **Routes, functie of taak:** `reiskostenRonde` stap 2 (`reiskosten.mjs:102-119`).
- **Regels:**
  - Alleen boekingen zonder reis en niet geannuleerd, op volgorde van begindatum, vluchten na hotels bij dezelfde datum (`reiskosten.mjs:105`).
  - Een bestaande reis van dezelfde persoon die tot een dag voor het begin of na het eind reikt, wordt verlengd en krijgt de plaats erbij (`reiskosten.mjs:106-108`).
  - Niet bij een hotel dat dezelfde nachten in een andere plaats valt dan een hotel dat al in de reis zit (`reiskosten.mjs:109-110`).
  - Niet als de reis een project heeft en de plaats bij een ander project hoort (`reiskosten.mjs:111`).
  - Anders een nieuwe reis (`reiskosten.mjs:114-116`).
  - Het project komt uit `reis_plek` voor die persoon en plaats (kleine letters) (`reiskosten.mjs:107`, `reiskosten.mjs:115`). `reis_plek` wordt gevuld als iemand een concept van een reis met een project bevestigt (`declaraties.mjs:105-106`; module Declaraties) en heeft startwaarden uit een migratie (`migraties/1276-reis-plek-project.sql:16-25`, namen niet overgenomen).
  - In de stand `schaduw` stopt de ronde hier (`reiskosten.mjs:120`).
- **Gegevens:** leest `reis_boeking`, `reis_plek`; schrijft `reis`, `reis_boeking.reis_id`.
- **Toets:** `reiskosten-toets.mjs:55-61` (schaduw: alleen de reis); `reiskosten-toets.mjs:188-196` (een reis per plek, het project van de plaats).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| stap 2 van `reiskostenRonde` | `reiskosten.mjs:102` |
