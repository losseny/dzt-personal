# HOM-12 Nieuws op Home lezen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De laatste vijf nieuwsberichten; een bericht klapt open met tekst en link. Openen telt als gelezen.
- **Stand in v1:** aan in de oude Home voor wie niet de rustige Home heeft (`portaal/portaal.js:799`). `[gecontroleerd]`.
- **Wie:** Iedereen voor wie `GET /api/jedag` nieuws geeft.
- **Schermen:** Home, oude skin.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/jedag`; schrijft `POST /api/jedag` met `{ gelezen: id }` (`portaal/portaal.js:260`, `portaal/portaal.js:1145`).
- **Regels:** Een link wordt alleen getoond als hij met `#`, één `/` of `https://` begint (`portaal/portaal.js:1139`). Een link met `#` gaat naar `/learning` (`portaal/portaal.js:1139`). Gelezen wordt één keer gemeld; een fout daarbij wordt genegeerd (`portaal/portaal.js:1142-1145`).
- **Gegevens:** Leest en schrijft via `/api/jedag` (module Je dag).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `nieuwsRegel`, `nieuws` | `portaal/portaal.js:1136`, `portaal/portaal.js:463` |
