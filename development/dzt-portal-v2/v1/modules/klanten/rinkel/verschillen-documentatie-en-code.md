# Rinkel: verschillen tussen documentatie en code

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Commentaar `migraties/1082-rinkel.sql:10`: een gesprek "hooguit een dag" bewaren | Gesprekken ouder dan een dag worden alleen gewist bij het volgende inkomende gesprek (`rinkel/routes.mjs:41-42`); er is geen achtergrondtaak. Zonder nieuw gesprek blijft een rij langer staan |
| Commentaar `rinkel/routes.mjs:5`: de regel "opent de tickets van die klant in DZT Service" | De regel heeft app `service` en pad `#klant/<klant_id>` (`rinkel/routes.mjs:38`); de inbox opent daarmee `/werk` of het adres van Service met dat pad (`inbox/inbox.js:16`, `inbox/inbox.js:129-134`). Of dat de tickets of de klantkaart toont, is niet nagelopen `[onbekend]` |
| Commentaar `rinkel/routes.mjs:6`: het nummer van de beller wordt nooit gelogd | Klopt voor het nummer; wel wordt het afzenderadres van een geweigerd verzoek gelogd (`rinkel/routes.mjs:25`) |
| `CLAUDE.md:1991-1993`: met `crm.postgres` werkt Wie belt er "ongewijzigd" | De module zelf leest geen flag; `klantData` kiest de bron (`klanten/routes.mjs:70`). Of de vorm van `telefoon` uit `crm_pagina` gelijk is aan die uit Notion, is niet nagelopen `[onbekend]` |
| `docs/handboek/moduleoverzicht.md:70`: per gebeurtenis een POST naar `/api/rinkel/<sleutel>` | Komt overeen (`server.mjs:1447`). De route staat niet in de routelijst van de inventaris omdat de server op het begin van het pad vergelijkt |
