# VND-44 Chiefs context uit de dag

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vóór elke vraag aan Chief levert de dag het moment, het laatste vertrek en de laatste voorbereidingscheck. Noemt de eigenaar een klant of persoon, dan zoekt de code die op en geeft de klantbriefing.
- **Stand in v1:** aan; geen route (`dag/routes.mjs:704-710`).
- **Wie:** alleen de eigenaar (`dag/routes.mjs:501`, `dag/routes.mjs:519`).
- **Schermen:** geen scherm; de lezers van Chief (`server.mjs:633-635`, module kantoor-motor).
- **Routes, functie of taak:** `chief` (`dag/routes.mjs:500`), `genoemd` (`dag/routes.mjs:518`), `namenIn` (`dag/routes.mjs:145`), `PERSOON_SQL` (`dag/routes.mjs:131`).
- **Regels:**
  - Nooit Google Routes (`dag/routes.mjs:498`, `dag/routes.mjs:516`).
  - Een vertrektijd die voorbij is, gaat niet mee; wel de aankomst van de live rit van de laatste 10 minuten (`dag/routes.mjs:503-508`).
  - Van de check alleen soort, stand en of er een QR is (`dag/routes.mjs:509-510`).
  - Genoemd: eerst een klantnaam; anders een afzender buiten DZT in de eigen zakelijke mail van de laatste 180 dagen; bij twee tot vier alleen hun namen, zodat Chief vraagt welke (`dag/routes.mjs:518-541`, `dag/routes.mjs:126-139`).
  - Woorden die geen naam zijn, staan in `GEEN_NAAM` met de voornamen van collega's (`dag/routes.mjs:142-144`, namen niet overgenomen).
- **Gegevens:** leest `mail_messages`, `mail_threads`, `mail_weging`, `mailbox_grants`, `app_users`, `klant`.
- **Toets:** `dag/toets-werkblok.mjs:32` (`standItems`) `[onbekend]` voor `genoemd`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `chief`, `genoemd`, `namenIn`, `PERSOON_SQL` | `dag/routes.mjs:131-150`, `dag/routes.mjs:500-542` |
