# ZOE-28 Wat is er nieuw: de release notes bij het openen van een app

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het openen van een app krijgt de gebruiker één keer een venster met de release notes sinds hij ze het laatst zag. Een note die zijn eigen melding oplost, staat erbij als "Jouw melding". Onderaan het venster van het belletje staat de versie die draait met een knop naar alle notes.
- **Stand in v1:** aan. Het scherm staat in `inbox/inbox.js`; de routes horen bij de module samenwerking (`releases/releases.mjs:18`, `releases/releases.mjs:31`).
- **Wie:** wie `GET /api/releases` mag; bij 404 gebeurt er niets (`inbox/inbox.js:404-405`).
- **Schermen:** `dialog.inbox-venster.wat-nieuw` op elke pagina met het belletje (`inbox/inbox.js:366-369`); de knop "Versie … · Wat is er nieuw" onderaan het venster van het belletje (`inbox/inbox.js:336-338`).
- **Routes, functie of taak:** `releases` (`inbox/inbox.js:403-408`) leest `GET /api/releases`; bij sluiten `POST /api/releases` met `{ gezien: <hoogste id> }` (`inbox/inbox.js:371-374`).
- **Regels:**
  - Het venster opent alleen als er nieuwe notes zijn en er geen ander venster open staat (`inbox/inbox.js:406`).
  - Sluiten met Gezien, het kruis, Escape of een tik ernaast telt als gezien (`inbox/inbox.js:369-374`, `inbox/inbox.js:394-396`).
  - Per note: de versie, de datum, de titel en de punten; met `jouw` het label "Jouw melding" (`inbox/inbox.js:385-393`).
  - De knop onderaan het belletje staat er alleen als er een versie is en er notes zijn; hij toont alle notes met de titel "Wat is er veranderd" (`inbox/inbox.js:337-338`).
  - Een andere fout dan 404 komt alleen als statuscode in de console (`inbox/inbox.js:405`).
- **Gegevens:** geen eigen opslag.
- **Toets:** geen toets gevonden voor dit scherm; de routes hebben `releases/toets.mjs` (andere module).
- **Zekerheid:** `[gecontroleerd]` voor dit bestand. De routes zijn niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `releases` | `inbox/inbox.js:403` |
| `toonNieuw` | `inbox/inbox.js:376` |
| Gezien melden bij sluiten | `inbox/inbox.js:371-374` |
| Knop onderaan het belletje | `inbox/inbox.js:336-338` |
