# RIT-03 Een rit wijzigen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker past zijn eigen rit aan zolang de week open is. Datum en agendapunt blijven wat ze waren.
- **Stand in v1:** aan; geen flag in de route (`ritten.mjs:222-233`).
- **Wie:** alleen de eigenaar van de rit met `rit.eigen`; voor ieder ander bestaat de rit niet (404) (`ritten.mjs:171-176`).
- **Schermen:** Command, het ritvenster (`app.js:1861`, RIT-06). De Uren-app past een rit aan via het stuk (module Uren, URN-28).
- **Routes, functie of taak:** `PUT /api/ritten/:id` (`ritten.mjs:222`).
- **Regels:**
  - De rij wordt vergrendeld (`FOR UPDATE`) en de week moet open zijn (`ritten.mjs:172-174`).
  - `row_version` moet gelijk zijn, anders 409 (`ritten.mjs:224`).
  - De keuring is die van RIT-02, met de datum en `agenda_id` van de bestaande rit (`ritten.mjs:225`).
  - Blijven betaalwijze en bedrag gelijk, dan blijft de Amex-koppeling staan; anders gaat ze los (`ritten.mjs:227`) en zoekt de server opnieuw (`ritten.mjs:230`).
  - Wordt het vervoer iets anders dan een auto, dan gaan gekoppelde parkeerbonnen los; de bon zelf blijft (`ritten.mjs:46-49`, `ritten.mjs:229`).
  - De kolommen `reis` en `doel` wijzigt deze route niet (`ritten.mjs:226`).
  - Audit `rit.gewijzigd` met vervoer en betaald (`ritten.mjs:231`).
- **Gegevens:** schrijft `rit`, `declaratie` (`rit_id` los); leest `uur_week`, `amex_transactie`.
- **Toets:** `toets.mjs:2073-2076` (niet andermans rit, datum ligt vast, oude versie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/ritten/:id'`, `wijzigbaar`, `bonnenLos`, `MET_AUTO` | `ritten.mjs:222`, `ritten.mjs:171`, `ritten.mjs:48`, `ritten.mjs:46` |
