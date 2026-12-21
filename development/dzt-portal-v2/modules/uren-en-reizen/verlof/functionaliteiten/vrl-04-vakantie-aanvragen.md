# VRL-04 Vakantie aanvragen

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker vraagt vakantie aan van een eerste tot een laatste dag, of een ochtend of middag op één dag, met een optionele notitie.
- **Stand in v1:** flag `verlof` (true) voor de eigenaar; voor het team achter `verlof.team` (false).
- **Wie:** iedereen voor wie Verlof aan staat, met een actieve HR-map en contracturen (`verlof/routes.mjs:200`, `verlof/routes.mjs:101`).
- **Schermen:** Uren-app › Verlof, knop "Vakantie aanvragen" (`urenapp/urenapp.js:1596`), venster `vAanvraag` met Eerste dag, Laatste dag, Deel en Notitie (`urenapp/urenapp.js:1546-1565`).
- **Routes, functie of taak:** `POST /api/verlof` met `soort: 'vakantie'` (`verlof/routes.mjs:197-218`); keuring in `keurAanvraag` (`verlof/routes.mjs:90-108`); de dagen in `dagenVan` (`verlof/routes.mjs:34-40`).
- **Regels:** alleen de velden `soort`, `van`, `tot`, `deel`, `duur_min`, `van_saldo`, `notitie` (`verlof/routes.mjs:92-93`). `van` is een geldige datum binnen 366 dagen terug en 550 dagen vooruit (`verlof/routes.mjs:95`, `verlof/routes.mjs:97`). Notitie hooguit 500 tekens, getrimd (`verlof/routes.mjs:96`, `verlof/routes.mjs:98`). Zonder contracturen 400 (`verlof/routes.mjs:101`). `tot` is standaard `van`, op of na `van` en hooguit 60 dagen later (`verlof/routes.mjs:102-103`). `deel` is `dag`, `ochtend` of `middag`; een halve dag is één dag (`verlof/routes.mjs:104-105`). Geen `duur_min` en niet van het saldo (`verlof/routes.mjs:106`). `dag_min` = contracturen per week gedeeld door vijf, vastgelegd bij het aanvragen (`verlof/routes.mjs:31`, `verlof/routes.mjs:107`, `migraties/1550-verlof.sql:15-16`). Alleen werkdagen tellen: geen zaterdag, zondag of feestdag (`verlof/routes.mjs:28`, `verlof/routes.mjs:38`, `mail/planblok.mjs:70-73`); valt er geen werkdag in, dan 400 (`verlof/routes.mjs:108`). Een halve dag telt `dag_min / 2`, afgerond (`verlof/routes.mjs:37`). Er is geen controle op het resterende verlofrecht of op overlap met een eerdere aanvraag `[gecontroleerd]` (`verlof/routes.mjs:90-122`, `verlof/routes.mjs:197-218`). De stand wordt `aangevraagd` (`migraties/1550-verlof.sql:29`); audit `verlof.aanvraag` met alleen de soort (`verlof/routes.mjs:215`); belletje naar de eigenaar (VRL-11). Het scherm stuurt bij een halve dag `tot = van` (`urenapp/urenapp.js:1559`) en stelt beide datums standaard op morgen (`urenapp/urenapp.js:1548`). Het venster gebruikt één Idempotency-Key per venster (`urenapp/urenapp.js:1547`, `urenapp/urenapp.js:1562`); de server eist die bij elke POST (`server.mjs:1133-1141`).
- **Gegevens:** schrijft `verlof`, `audit_event`, `inbox`; leest `hr_medewerker`.
- **Toets:** `verlof/toets.mjs:11-14`, `verlof/toets.mjs:44-47`, `verlof/toets.mjs:51` (keuring en werkdagen); `verlof/toets.mjs:100-102`, `verlof/toets.mjs:108` (via de route).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurAanvraag`, `dagenVan`, `werkdag`, `dagMin` | `verlof/routes.mjs:90`, `verlof/routes.mjs:34`, `verlof/routes.mjs:28`, `verlof/routes.mjs:31` |
| `'POST /api/verlof'` | `verlof/routes.mjs:197` |
| `vAanvraag` | `urenapp/urenapp.js:1546` |
| CHECK op vakantie | `migraties/1550-verlof.sql:34-35` |
