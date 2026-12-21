# MLN-36 De offertewijziging uitvoeren en melden

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de uitvoerder zet beide concepten in DZT Mail als voorstel in Command; pas de klik van de eigenaar zet ze in Gmail. Het Kantoor krijgt een melding met links naar beide concepten. Nooit verstuurd.
- **Stand in v1:** achter het beleid van de actie in de uitvoerder (`mail/notion-todo.mjs:198-199`, `mail/notion-todo.mjs:211-216`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de concepten op naam van de actor van de mailbox (`mail/offertewijziging.mjs:244`).
- **Schermen:** de concepten als voorstel in Command; de melding van de secretaris (module Kantoor).
- **Routes, functie of taak:** `voerWijzigingUit` (`mail/offertewijziging.mjs:230-249`); `meldingWijziging` (`mail/offertewijziging.mjs:252-257`), aangeroepen in `kantoor/motor.mjs:1147`.
- **Regels:**
  - Een dagbudget voor concepten (`DAG_MAX` uit `mail/concepten-ai.mjs`); op: opnieuw later met `budget_op`. De teller gaat omhoog voor `stelVoor` draait (`mail/offertewijziging.mjs:235-238`, `mail/concepten-ai.mjs:22`).
  - Geen tweede concept naast een open concept in hetzelfde gesprek (`mail/offertewijziging.mjs:232-233`, `mail/offertewijziging.mjs:243`).
  - Geen van beide concepten: `mislukt` met de codes (`mail/offertewijziging.mjs:239`).
  - Elk concept via `maakAi` als allen beantwoorden, met voorstel `offertewijziging` (`mail/offertewijziging.mjs:244-245`). Het concept aan de klant wordt het doel, dat aan de leverancier de markering (`mail/offertewijziging.mjs:246`, `mail/notion-todo.mjs:219`).
  - De melding is een vaste tekst met alleen het onderwerp uit de mail en links naar beide concepten (`mail/offertewijziging.mjs:251-256`).
- **Gegevens:** schrijft `mail_weging_dag`, `mail_drafts`, `mail_actie`.
- **Toets:** `kantoor/toets-prijsaanvraag.mjs:91-118` (herkennen, sleutel, woordtoets); voor `voerWijzigingUit` geen toets gevonden in de gelezen koppen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voerWijzigingUit`, `meldingWijziging` | `mail/offertewijziging.mjs:230`, `mail/offertewijziging.mjs:252` |
