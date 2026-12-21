# KLA-03 Laatste contact: mail, agenda en todo's

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op het profiel het laatste mailcontact (binnen en van ons), de vijf nieuwste gesprekken, de laatste en volgende afspraak en de open todo's van de eigenaar bij deze klant. Los geladen, omdat de agenda tijd kan kosten.
- **Stand in v1:** aan, zonder flag (`klanten/routes.mjs:417-446`). `[gecontroleerd]`.
- **Wie:** elk account voor het deel uit Notion; mail met `mail.gebruiken` en een grant op een mailbox (`klanten/routes.mjs:432`, `klanten/routes.mjs:125`); agenda en todo's alleen de eigenaar (`klanten/routes.mjs:438`, `klanten/routes.mjs:145`).
- **Schermen:** Command `#klant/<id>`, regel Laatste contact en het ingeklapte blok (`app.js:8968-9010`). De module Projecten leest de recente gesprekken in het proces (`server.mjs:1051`).
- **Routes, functie of taak:** `GET /api/klanten/:id/contact` (`klanten/routes.mjs:417`), met `mail` (`klanten/routes.mjs:124-137`) en `todosPerKlant` (`klanten/routes.mjs:144-162`).
- **Regels:** 404 als de klant niet bestaat (`klanten/routes.mjs:419`); zonder gekoppeld profiel alleen het Notion-deel (`klanten/routes.mjs:431`); mail alleen uit mailboxen met een grant, zonder privé, spam, prullenbak of verwijderd (`klanten/routes.mjs:113`, `klanten/routes.mjs:121`); per richting het nieuwste bericht en vijf recente gesprekken (`klanten/routes.mjs:129-133`); de naam uit de contactpersonen als het adres daar staat (`klanten/routes.mjs:92`, `klanten/routes.mjs:134`); een sleutel die ook bij een andere klant hoort staat onder `gedeeld`, een adres alleen als "een contactadres" (`klanten/routes.mjs:426-430`); todo's alleen via het Gmail-gesprek, nooit op naam (`klanten/routes.mjs:139-162`); de agenda van 120 dagen terug tot 60 dagen vooruit met een grens van 7000 ms, daarna `{ fout: true }` (`klanten/routes.mjs:35`, `klanten/routes.mjs:439-443`); alleen afspraken die `agendaSuggesties` overlaat (`klanten/routes.mjs:442`, `klanten/kern.mjs:119-142`).
- **Gegevens:** leest `mail_messages`, `mail_threads`, `mailbox_grants`, `app_users`, `mail_weging`, `klant`; de agenda van de eigenaar via `agenda` (module Vandaag en dag); de todo's via `GET /api/todo` (`server.mjs:597`).
- **Toets:** `klanten/toets.mjs:297` (mail per grant, agenda alleen voor de eigenaar), `klanten/toets.mjs:221` (todo's).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/klanten/:id/contact'`, `mail`, `basisVan`, `todosPerKlant` | `klanten/routes.mjs:417`, `klanten/routes.mjs:124`, `klanten/routes.mjs:107`, `klanten/routes.mjs:144` |
