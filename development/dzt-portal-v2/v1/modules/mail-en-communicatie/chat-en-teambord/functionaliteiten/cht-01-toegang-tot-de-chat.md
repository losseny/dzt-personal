# CHT-01 Toegang tot de chat

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bepaalt wie de chat kan gebruiken: alleen actieve collega's met een DZT-adres; een gesprek alleen voor wie erin zit, ook voor de eigenaar.
- **Stand in v1:** aan. De routes van de chat kijken naar geen vlag, behalve scherm delen en koppelbaar (`chat/routes.mjs:160-301`). Het menu-item Chat staat achter `teambord` (zie CHT-18).
- **Wie:** iedereen die aan `TEAM` voldoet: `actief`, rol niet `agent`, `partner`, `marketing`, `klant` of `kantoorscherm`, e-mail eindigt op `@dztechnologies.nl` (`chat/routes.mjs:23`).
- **Schermen:** geen eigen scherm; geldt voor CHT-02 tot en met CHT-17.
- **Routes, functie of taak:** `poort` voor `GET /api/chat` en `POST /api/chat` (`chat/routes.mjs:35-38`); `lid` voor elke route met `:id` (`chat/routes.mjs:40-44`); `alleenEigenaar` voor `GET /api/chatkoppeling` en `GET /api/chatkoppeling/:id` (zie CHT-16).
- **Regels:**
  - De agent krijgt altijd 404 `onbekend` (`chat/routes.mjs:36`, `chat/routes.mjs:41`).
  - `lid` eist in één query dat de aanvrager lid is van het gesprek en aan `TEAM` voldoet (`chat/routes.mjs:42-43`). Wie geen lid is, krijgt 404, ook de eigenaar.
  - Een account dat niet meer actief is, valt buiten `TEAM` en krijgt 404; zijn berichten blijven staan (`chat/routes.mjs:23`, `migraties/1081-chat.sql:3`).
  - Host: de chatroutes staan in `WERK_PAD` (`server.mjs:250`) en daarmee op `service.`, `projecten.` en het portaal (`server.mjs:276`).
  - De rol stagiair op `app.`: `STAGIAIR_ROUTES` laat `GET|POST /api/chat`, `/api/chat/:id`, `/scherm` en `/koppelbaar` toe (`server.mjs:328`, `server.mjs:1589`).
  - De rol partner: geen chat in `PARTNER_ROUTES` (`server.mjs:339-344`, `server.mjs:1554-1557`).
  - `chatkoppeling` staat in `AGENT_NOOIT` (`server.mjs:392`).
- **Gegevens:** leest `gebruiker`, `chat_lid`.
- **Toets:** `chat/toets.mjs:34` (C2: alleen actieve accounts van DZT), `chat/toets.mjs:69` (C3: geen lid, geen toegang, ook de eigenaar niet), `chat/toets.mjs:312` (C4: vertrokken collega); `werk/toets-partner.mjs:193-196`; `kantoorscherm/toets.mjs:215`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TEAM`, `poort`, `lid` | `chat/routes.mjs:23`, `chat/routes.mjs:35`, `chat/routes.mjs:40` |
| `WERK_PAD`, `STAGIAIR_ROUTES`, `AGENT_NOOIT` | `server.mjs:250`, `server.mjs:327-329`, `server.mjs:392` |
