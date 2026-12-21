# Facturen: open vragen en niet onderzocht

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor Dennie of Losseny

1. Is `2026-11-28` de bedoelde grens voor uitgeven en voor uren, nu `CLAUDE.md:283-289` nog 1-1-2027 noemt (zie [verschillen](verschillen-documentatie-en-code.md))?
2. Mag de route `PUT /api/facturen/:id/klant` ook bij een uitgegeven factuur werken (knelpunt 7)?
3. Moeten de bedrijfsgegevens (met IBAN) onder het geldslot vallen, of is `beheer.bedrijf` voor admin en techlead bedoeld (knelpunt 6)?
4. Hoort `overdracht_status` naast de automatische stand bij Exact te blijven (knelpunt 3)? `CLAUDE.md:316` noemt het als open vraag of de verzending naar Exact bij betaald moet gebeuren.
5. Mogen Harvest-concepten in de tegel op Geld meetellen terwijl het overzicht ze weglaat (knelpunt 4)?

## Buiten de code (stand in productie)

6. Of de vlag `mcp.factuur` in productie aan staat `[onbekend]` (beginwaarde `false`, `migraties/1505-mcp-factuur.sql:6`).
7. Of `UREN_PG` in productie leeg is, zodat de taak `factuurmail` en de back-up na uitgeven draaien `[onbekend]` (`server.mjs:1765`, `server.mjs:2262`).
8. Of Chrome op de server op een van de twee paden staat `[onbekend]` (`factuur_pdf.mjs:22`).
9. Hoeveel facturen en Harvest-rijen er zijn en hoe snel de lijst is `[onbekend]`.
10. Welke waarde het tweede slot van de eigenaar heeft (dicht of schaduw) `[onbekend]` (`server.mjs:1530-1538`).

## Niet onderzocht

- `termijnen.mjs` (`maakTermijnFacturen`), `care.mjs` (de Care-regels op een factuur), `po/po.mjs` (hoe het voorstel ontstaat), `inkoop/exact.mjs` (`verkoopRonde`), `harvest.mjs` (`harvestUitArchief`, `importeerFacturen`), `gmail.mjs` (`volgConcept`, `concept`, handtekening), `mail/verstuur.mjs` en `backup.mjs` buiten regels 236-250.
- De afhandeling van de sleutel bij herhaalde verzoeken in `server.mjs`.
- `sales/toets.mjs`, `kantoor/toets.mjs` en `po/toets-voorstel.mjs` zijn alleen gezocht, niet gelezen.
- De onderdelen van `sales/schermen.js` die niet over facturen gaan (offertes, inkoop, AMEX, analyse).
