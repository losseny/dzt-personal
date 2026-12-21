# HOM-26 Documenten en klaargezette PDF's bij de afspraken

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Onder een afspraak in Je dag staan de documenten die bij die meeting zijn gelegd en wat nog nodig is. Een klaargezette PDF die bij geen afspraak hoort staat onderaan de tijdlijn.
- **Stand in v1:** aan (`portaal/portaal.js:146-163`). `[gecontroleerd]`.
- **Wie:** De eigenaar met de rustige Home.
- **Schermen:** Home, het paneel Je dag.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/meetingvoorbereiding` en `GET /api/klaargezet`; een PDF opent via `GET /api/klaargezet/:id` (`portaal/portaal.js:149`, `portaal/portaal.js:162`).
- **Regels:** Een bijlage komt bij de afspraak met hetzelfde id (`portaal/portaal.js:157`). Een PDF die al bij een afspraak staat komt niet nog eens los (`portaal/portaal.js:160`). Zonder tijdlijn gebeurt er niets (`portaal/portaal.js:150-151`).
- **Gegevens:** Leest via routes buiten deze module; schrijft niets.
- **Toets:** `portaal/toets.mjs:520` (Klaargezet: alleen PDF's, voor een ander dan de eigenaar 404).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok in `eigenaarBlokken` | `portaal/portaal.js:149-163` |
