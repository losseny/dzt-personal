# MLW-40 Je wacht op: de lijst met vaste regels

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gesprekken waarin de gebruiker het laatst schreef, in de laatste veertien dagen. Drie vaste regels zonder model verbergen er een deel: doorgestuurd naar een collega, een verstuurde offerte die Opvolgen in Sales volgt, een prijsaanvraag van een open offertedossier. Het oordeel van het model (MLW-41) kan er nog meer verbergen.
- **Stand in v1:** aan (`mail/routes.mjs:691-692`). `[gecontroleerd]`.
- **Wie:** een `editor`-grant op de mailbox (`mail/wachten.mjs:36`).
- **Schermen:** Command `#mail`, map Je wacht op (`app.js:3436-3440`, module mail-kern MLK-21); de werklijst (`mail/werklijst.mjs:14`) en Je dag (`dag/routes.mjs:36`) gebruiken dezelfde lijst.
- **Routes, functie of taak:** `GET /api/v1/waiting` (`mail/routes.mjs:691-692`); `wachtLijst` (`mail/wachten.mjs:30-58`), `staatLos` (`mail/wachten.mjs:22-27`).
- **Regels:** het laatste bericht (inkomend of uitgaand) is uitgaand en jonger dan `WACHT_MAX_DAGEN` (14) dagen; hooguit 300 gesprekken (`mail/wachten.mjs:16`, `mail/wachten.mjs:37-41`). Intern: alle ontvangers op het eigen domein (`mail/wachten.mjs:48-49`). Bij een collega: intern en het onderwerp begint met een doorstuurvoorvoegsel (`mail/wachten.mjs:17`, `mail/wachten.mjs:50`). Offerte: niet intern en een verstuurd offertenummer van minstens zes tekens met een cijfer staat los in het onderwerp (`mail/wachten.mjs:42`, `mail/wachten.mjs:51`). Prijsaanvraag: niet intern en het gesprek hoort bij een offertedossier in concept of `[<nummer>]` staat in het onderwerp (`mail/wachten.mjs:43-45`, `mail/wachten.mjs:52`). Wachtend: geen regel en geen oordeel of oordeel `wacht` (`mail/wachten.mjs:56`). De route geeft de wachtende gesprekken en de verborgen met alleen id, onderwerp, regel, oordeel en collega (`mail/routes.mjs:691-692`).
- **Gegevens:** leest `mail_threads`, `mailboxes`, `mailbox_grants`, `mail_messages`, `mail_wacht`, `offerte`, `offerte_inkoop`.
- **Toets:** `mail/toets.mjs:708` (Gevraagd aan jou en Je wacht op).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wachtLijst`, `staatLos`, `DOORGESTUURD` | `mail/wachten.mjs:30`, `mail/wachten.mjs:22`, `mail/wachten.mjs:17` |
