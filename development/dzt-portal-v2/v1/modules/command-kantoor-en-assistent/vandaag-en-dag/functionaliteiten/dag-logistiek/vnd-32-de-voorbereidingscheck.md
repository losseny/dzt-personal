# VND-32 De voorbereidingscheck: toegang, parkeren, lijst en plek

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor elke training of elk bezoek op locatie vandaag en morgen zoekt de code in de eigen mail of toegang, parkeren en een aanwezigheidslijst geregeld zijn. Ontbreekt de plek in de agenda, dan zoekt de code die op.
- **Stand in v1:** aan, regel zonder model (`dag/voorbereiding.mjs:1-9`, `dag/routes.mjs:269-336`).
- **Wie:** alleen de eigenaar.
- **Schermen:** het startscherm en Je dag (veld `voorbereiding` van `GET /api/dag`, `dag/routes.mjs:1141`).
- **Routes, functie of taak:** `voorbereiding` in `dag/routes.mjs:293-336`; `opLocatie`, `checkVoor`, `plekUitAgenda`, `reeksVan`, `klantZoek` (`dag/voorbereiding.mjs:27`, `dag/voorbereiding.mjs:148`, `dag/voorbereiding.mjs:47`, `dag/voorbereiding.mjs:58`, `dag/voorbereiding.mjs:204`).
- **Regels:**
  - Alleen inkomende mail in de eigen mailbox, zakelijk volgens de weging, geen reisbevestiging (`dag/voorbereiding.mjs:2-5`, `dag/voorbereiding.mjs:90`).
  - Alleen mail die bij de afspraak hoort: van die klant, of niet van de klant van een andere afspraak die dag (`dag/routes.mjs:302-304`, `dag/voorbereiding.mjs:140-147`).
  - Per punt geregeld of niet; lijst alleen bij een training (`dag/voorbereiding.mjs:144-147`).
  - Een parkeerticket in een `.eml` wordt vers uit Gmail gelezen, alleen in het geheugen (`dag/routes.mjs:282-292`).
  - De plek: het reisblok of een afspraak met dezelfde klant, een eerdere rit van dezelfde reeks, of een regel in de mail van wie de toegang regelde (`dag/routes.mjs:308-314`).
  - Ontbreekt de lijst en is er een contact, dan een voorstel voor een concept ([VND-33](vnd-33-concept-voor-de-aanwezigheidslijst.md)) (`dag/routes.mjs:315`, `dag/routes.mjs:328`).
  - Bewaard 10 minuten; de laatste check blijft in het geheugen (`dag/routes.mjs:52`, `dag/routes.mjs:333`).
- **Gegevens:** leest `mail_messages`, `mail_threads`, `mail_weging`, `mailbox_grants`, `klant`, `rit`, `externe_bron`.
- **Toets:** `dag/toets.mjs:150` `[onbekend]` of de check daarin gedekt is.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorbereiding`, `parkeerVers` | `dag/routes.mjs:283-336` |
| `CHECK_SQL`, `CHECK_WOORDEN`, `checkVoor`, `PLEK_RIT_SQL`, `PLEK_MAIL_SQL` | `dag/voorbereiding.mjs:64-196` |
