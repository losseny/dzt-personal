# MLK-48 Concepten en handtekeningen in de facade

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de routes voor concepten in DZT (lijst, maken, lezen, bewaren, handtekening erin, in Gmail zetten, weggooien), voor handtekeningen en voor bijlagen staan in de facade. De logica staat in `mail/concepten.mjs` en `mail/naar-gmail.mjs`, die bij de module mail-weging-en-concepten horen. Hier alleen wat de facade zelf doet.
- **Stand in v1:** aan; `POST /attachments` geeft altijd 409 "Bijlagen staan nog uit" (`mail/routes.mjs:880`). `[gecontroleerd]` voor de facade.
- **Wie:** wie een grant heeft; zie de regels.
- **Schermen:** Command `#concept/<id>` en `#concepten` (module mail-weging-en-concepten); het losse venster (MLK-47); de handtekening in de instellingen (`app.js:4399`).
- **Routes, functie of taak:** `GET /api/v1/drafts` (`mail/routes.mjs:831`); `POST /api/v1/drafts` (`mail/routes.mjs:832`); `GET /api/v1/drafts/:id` (`mail/routes.mjs:833`); `PATCH /api/v1/drafts/:id` (`mail/routes.mjs:834-856`); `POST /api/v1/drafts/:id/signature` (`mail/routes.mjs:857`); `POST /api/v1/drafts/:id/gmail` (`mail/routes.mjs:859-875`); `POST /api/v1/drafts/:id/discard` (`mail/routes.mjs:876`); `GET /api/v1/signatures` (`mail/routes.mjs:877`); `POST /api/v1/signatures` (`mail/routes.mjs:878`); `PATCH /api/v1/signatures/:id` (`mail/routes.mjs:879`); `POST /api/v1/attachments` (`mail/routes.mjs:880`).
- **Regels:** een rapport als bijlage bij PATCH: niet voor het agent-account of de rollen stagiair, partner, marketing en klant (403); alleen naar de klant van dat rapport, anders 422; een vers leeg concept wordt dan weer weggegooid (`mail/routes.mjs:835-853`). Naar Gmail: een voorstel nooit via het agent-account (403 `voorstel_alleen_klik`); het agent-account nooit naar een adres dat het systeem nooit zag (`mail/routes.mjs:860-866`). Na Zet in Gmail zet `bijBestelling` de inkoopregels op besteld, behalve voor het agent-account; een fout daar raakt het concept niet (`mail/routes.mjs:871-873`). Foutcodes worden statussen (`mail/routes.mjs:870`). Een body onder `/api/v1/drafts` mag tot 1 153 434 bytes (`server.mjs:1611`).
- **Gegevens:** `mail_drafts`, `mail_signatures`, `klant_document`, `klant` (via de logica in de andere module).
- **Toets:** `mail/toets.mjs:382-466` (fase 4), `mail/toets.mjs:1377`.
- **Zekerheid:** `[gecontroleerd]` voor wat in `mail/routes.mjs` staat.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De conceptroutes in de facade | `mail/routes.mjs:831` |
| `maakConcepten`, `zetInGmail`, `rapportFout`, `weigerNieuw`, `bijBestelling` | `mail/concepten.mjs`, `mail/naar-gmail.mjs`, `mail/adrescheck.mjs`, `orders/inkoopstatus.mjs` |
