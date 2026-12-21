# MLN-29 Afsluitconcept, offertewijziging en heropenen uitvoeren

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** drie soorten mailacties die de uitvoerder doorgeeft: een afsluitconcept bij een afgewezen offerte, de twee concepten bij een offertewijziging (beschreven in [MLW-49](../../../mail-weging-en-concepten/functionaliteiten/offertewijziging/mlw-49-de-offertewijziging-uitvoeren-en-melden.md); `mail/offertewijziging.mjs` hoort sinds 21 december 2026 bij de module mail-weging-en-concepten) en het heropenen van een todo (MLN-31). Nooit verstuurd.
- **Stand in v1:** achter het beleid van de actie (MLN-25). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde.
- **Schermen:** het concept verschijnt als voorstel in Command (module van de concepten).
- **Routes, functie of taak:** de takken `afsluiting` (`mail/notion-todo.mjs:200-210`) en `offertewijziging` of `heropen` (`mail/notion-todo.mjs:211-221`) in `voerActiesUit`.
- **Regels:**
  - Afsluiting: `schrijfAfsluiting` maakt het concept (idempotent per bericht en versie); daarna krijgt het concept het voorstel `afsluiting`; geen concept mogelijk: `mislukt`; anders opnieuw tot vijf pogingen (`mail/notion-todo.mjs:201-209`).
  - Offertewijziging: `voerWijzigingUit` uit `mail/offertewijziging.mjs` (module mail-weging-en-concepten) met `maakAi` van de concepten; het concept aan de leverancier komt als markering op de actie (`mail/notion-todo.mjs:213-219`).
  - Heropenen: `heropen` met de Notion-functie (`mail/notion-todo.mjs:213`).
  - Een fout met een poging: na vijf pogingen `mislukt` (`mail/notion-todo.mjs:217-218`).
- **Gegevens:** schrijft `mail_actie`, `mail_drafts.voorstel`.
- **Toets:** `mail/toets.mjs:1295-1320` (afsluiting); `kantoor/toets-prijsaanvraag.mjs:399-426` (offertewijziging via `voerActiesUit`).
- **Zekerheid:** `[gecontroleerd]`. `schrijfAfsluiting` (`mail/concepten-ai.mjs`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Takken `afsluiting`, `offertewijziging`, `heropen` | `mail/notion-todo.mjs:200`, `mail/notion-todo.mjs:211` |
