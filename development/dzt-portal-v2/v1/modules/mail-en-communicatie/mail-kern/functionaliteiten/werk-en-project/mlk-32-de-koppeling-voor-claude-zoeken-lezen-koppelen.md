# MLK-32 De koppeling voor Claude: zoeken, lezen en koppelen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zoekt in de zakelijke mail van de eigenaar, leest een gesprek (nieuwste 20 berichten, ingekort) met het voorstel van de koppelregel en hangt een gesprek aan een project. Privé en niet gewogen bestaan hier niet.
- **Stand in v1:** aan (`mail/routes.mjs:491-529`); de MCP-tools `mail_zoeken`, `gesprek_lezen` en `gesprek_koppelen` (`mcp-tools.mjs:283-302`). `[gecontroleerd]`.
- **Wie:** het agent-account of de eigenaar zelf; anders 404 (`mail/routes.mjs:493`). Het werkt altijd als de mail-actor van de eigenaar (`mail/routes.mjs:494-495`). De drie paden staan in `AGENT_ROUTES` (`server.mjs:383-384`).
- **Schermen:** geen scherm; Claude via MCP.
- **Routes, functie of taak:** `GET /api/v1/koppeling/zoek?q=&project=&klant=` (`mail/routes.mjs:496-512`); `GET /api/v1/koppeling/gesprek/:id` (`mail/routes.mjs:513-528`); `POST /api/v1/koppeling/gesprek/:id/project` (`mail/routes.mjs:516-519`).
- **Regels:** alleen gesprekken uit gewone mailboxen, met de nieuwste weging niet privé en niet spam; zonder weging telt het als privé (`mail/routes.mjs:70-73`, `mail/routes.mjs:489-490`). Ook een onderwerp dat volgens `lijktPrive` privé lijkt, valt weg (`mail/routes.mjs:509`, `mail/routes.mjs:515`). Zoeken vraagt `q` van minstens 2 tekens, een project of een klant (`mail/routes.mjs:498`); hooguit 25 resultaten (`mail/routes.mjs:509`). Lezen: hooguit 20 berichten, 8 000 tekens per bericht en 30 000 in totaal (`mail/routes.mjs:521-527`). Koppelen gaat via `koppelProject` met een `Idempotency-Key` (`mail/routes.mjs:516-519`). Een andere methode geeft 405 (`mail/routes.mjs:520`). Nooit inhoud in een log (`mail/routes.mjs:490`).
- **Gegevens:** leest `mail_threads`, `mailboxes`, `mailbox_grants`, `mail_weging`, `mail_messages`, `mail_thread_projects`, `project`, `klant`, `app_users`, `gebruiker`; schrijft via MLK-28.
- **Toets:** `mail/toets.mjs:3639-3646`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KOPPEL_ZAKELIJK`, `KOPPEL_PROJECT`, de koppelingsroutes | `mail/routes.mjs:71`, `mail/routes.mjs:74`, `mail/routes.mjs:491` |
| `mail_zoeken`, `gesprek_lezen`, `gesprek_koppelen` | `mcp-tools.mjs:283`, `mcp-tools.mjs:292`, `mcp-tools.mjs:298` |
