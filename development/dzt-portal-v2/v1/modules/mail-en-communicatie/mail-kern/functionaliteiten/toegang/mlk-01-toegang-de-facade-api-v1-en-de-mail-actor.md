# MLK-01 Toegang tot DZT Mail: de facade `/api/v1` en de mail-actor

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vraag aan DZT Mail gaat via één eigen router onder `/api/v1/`. De server keurt eerst het recht `mail.gebruiken` en de CSRF-regel, zoekt bij de ingelogde gebruiker de mail-actor (`app_users`) en geeft het pad aan `mail.route`. De router vertaalt fouten naar vaste codes en statussen.
- **Stand in v1:** aan; geen flag op de router zelf (`server.mjs:1607-1614`). `[gecontroleerd]`.
- **Wie:** iedereen met `mail.gebruiken`; zonder dat recht 403 met "Mail staat voor dit account uit" (`server.mjs:1608`). Wat iemand ziet, hangt verder af van `mailbox_grants` (zie [regels-en-grenzen](../../regels-en-grenzen.md)). Het agent-account heeft `mail.gebruiken` als vast recht (`server.mjs:377`) en mag alleen de routes in `AGENT_ROUTES` (`server.mjs:380-384`).
- **Schermen:** geen eigen scherm; alle schermen van DZT Mail gebruiken deze router.
- **Routes, functie of taak:** de ingang in `server.mjs:1607-1614`; `route` (`mail/routes.mjs:460-893`); `actor` (`mail/routes.mjs:156-163`); de onbekende route geeft 404 `not_found` (`mail/routes.mjs:881`).
- **Regels:** een verzoek dat geen GET is, gaat door `csrf` (`server.mjs:1609`). Een body mag 64 KB zijn; onder `/api/v1/drafts` tot 1 153 434 bytes (`server.mjs:1611`). Na elk verzoek dat geen GET is, vergeet de server de lijst van Open (`server.mjs:1613`). De actor wordt alleen geschreven bij een nieuwe gebruiker of een andere naam (`mail/routes.mjs:157-162`); hij geeft geen rechten (`mail/routes.mjs:155`). Een id in het pad telt alleen als uuid (`mail/routes.mjs:463`). Een `Fout` wordt `{ fout, error.code }`; een `AppError` of `GmailError` krijgt zijn status uit `GMAIL_STATUS`, anders 503 bij `retryable` of 502 (`mail/routes.mjs:883-891`, `mail/routes.mjs:79-80`). Bij een 404 noemt het antwoord nooit de oorzaak. De tekst verschilt: `niet gevonden` bij een `AppError` of `GmailError` met 404 (`mail/routes.mjs:888`), `onbekend` bij een onbekende route (`mail/routes.mjs:881`) en bij de oude systeemconcepten voor wie niet de eigenaar is (`mail/routes.mjs:798`) en de code `niet_gevonden` bij Ongedaan (`mail/routes.mjs:741`). Voor Verstuur, Verwijder, Herstel en `/api/v1/concepten` zet de server `ik.access` alleen bij een geldige Access-JWT van dezelfde persoon op hetzelfde verzoek (`server.mjs:1595`). Op het portaal staat alleen `POST /api/v1/threads/:id/done` in `PORTAAL_PAD` (`server.mjs:267`).
- **Gegevens:** schrijft en leest `app_users`.
- **Toets:** `mail/toets.mjs:142` (fase 1: identiteit, rechten, gesloten bron).
- **Zekerheid:** `[gecontroleerd]`. Hoe `csrf` en `lees` werken, staat buiten de module en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De ingang `/api/v1/`, `maakMail`, `route`, `actor`, de foutvertaling | `server.mjs:1607`, `server.mjs:466`, `mail/routes.mjs:460`, `mail/routes.mjs:156`, `mail/routes.mjs:883` |
| `AGENT_RECHTEN`, `AGENT_ROUTES` | `server.mjs:377`, `server.mjs:380` |
