# RNK-01 De webhook ontvangen en de afzender toetsen

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Rinkel stuurt per gebeurtenis een POST naar `/api/rinkel/<sleutel>`. Het portaal neemt hem alleen aan met een geldige sleutel
  in het adres én vanaf een van de afzenderadressen van Rinkel, antwoordt meteen en verwerkt de gebeurtenis daarna.
- **Stand in v1:** aan; geen flag in de route (`server.mjs:1445-1452`).
- **Wie:** geen gebruiker; de route ligt vóór de identiteit (`server.mjs:1445`). De afzender: zie Regels.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /api/rinkel/<sleutel>` (`server.mjs:1447`); `maakRinkel().sleutel(req, pad)` (`rinkel/routes.mjs:20-27`);
  daarna `maakRinkel().ontvang(b)` (`rinkel/routes.mjs:29-48`, zie RNK-03 tot en met RNK-06).
- **Regels:**
  - Het pad moet `/api/rinkel/` zijn met precies 43 tekens uit `A-Z`, `a-z`, `0-9`, `_` en `-` (`rinkel/routes.mjs:14`, `rinkel/routes.mjs:21-22`).
  - Het adres in de kop `cf-connecting-ip` moet in `RINKEL_IPS` staan: twee vaste adressen (`rinkel/routes.mjs:13`, `rinkel/routes.mjs:23-25`).
    Zonder die kop wordt geweigerd, met de logregel `geen_ip`; met een ander adres de logregel `vreemd_ip` met dat adres
    (`rinkel/routes.mjs:24-25`).
  - De sleutel wordt gehasht met SHA-256 (`sleutelHash`, `locatie/kern.mjs:58`) en moet als `actief` in `rinkel_sleutel` staan
    (`rinkel/routes.mjs:26`). Een databasefout telt als geen sleutel (`rinkel/routes.mjs:26`, `.catch(() => null)`).
  - Bij een weigering valt het verzoek door naar de rest van de server; volgens het commentaar geeft dat hetzelfde antwoord als een route
    die niet bestaat (`server.mjs:1445-1446`, `rinkel/routes.mjs:19`). Welk antwoord dat precies is, is niet nagelopen `[onbekend]`.
  - De body wordt gelezen met een grens van 4096 bytes (`server.mjs:1448`); groter geeft 413, geen JSON-object geeft 400 (`server.mjs:1103-1109`).
  - Eerst `200 { ok: true }`, dan verwerken; een fout bij verwerken komt alleen in het log met de foutcode (`server.mjs:1449-1450`).
    Volgens het commentaar wil Rinkel binnen 2 seconden een 200 (`server.mjs:1446`).
  - Geen bon en geen audit (`server.mjs:1446`).
  - De soort gebeurtenis volgt uit de velden, Rinkel stuurt geen naam mee (`rinkel/routes.mjs:28`): met `answeredBy` is het opnemen (RNK-06),
    met `from` een inkomend gesprek (RNK-04). Het veld `id` moet 1 tot 64 tekens uit `A-Z`, `a-z`, `0-9`, `_` en `-` zijn, anders `geen_id`
    (`rinkel/routes.mjs:30-31`); zonder beide velden `onbekend_soort` (`rinkel/routes.mjs:41`). Deze codes gaan niet terug naar Rinkel; ze
    zijn er voor de toets (`rinkel/routes.mjs:28`).
- **Gegevens:** leest `rinkel_sleutel`.
- **Toets:** `rinkel/toets.mjs:44-48` (sleutel, vreemd adres, geen adres, ingetrokken, te kort pad); `rinkel/toets.mjs:65-66` (`geen_id`,
  `onbekend_soort`). De route in `server.mjs` zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; het antwoord bij weigering `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De route | `server.mjs:1447` |
| `sleutel(req, pad)` | `rinkel/routes.mjs:20` |
| `RINKEL_IPS` | `rinkel/routes.mjs:13` |
| `PAD` | `rinkel/routes.mjs:14` |
| `lees(req, max)` | `server.mjs:1103` |
