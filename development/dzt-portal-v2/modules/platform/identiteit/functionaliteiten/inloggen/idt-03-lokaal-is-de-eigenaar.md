# IDT-03 Lokaal is de eigenaar

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een aanvraag op het lokale adres van de machine zonder Cloudflare-koppen geldt als het account van de eigenaar, zonder inloggen.
- **Stand in v1:** aan (`server.mjs:426`).
- **Wie:** wie op de machine zelf een aanvraag doet.
- **Schermen:** geen eigen scherm; alle schermen van Command op het lokale adres.
- **Routes, functie of taak:** geen route; `maakWie` (`server.mjs:426`) en `gebruiker` (`server.mjs:515-516`).
- **Regels:** Lokaal is de host `127.0.0.1` of `localhost` met de poort uit `POORT` (`server.mjs:223`, `server.mjs:323`). Staat een van de koppen `cf-connecting-ip`, `cf-ray`, `cdn-loop` of `cf-access-jwt-assertion` in de aanvraag, dan is het niet lokaal (`server.mjs:367`, `server.mjs:426`). Het account wordt gezocht op het e-mailadres in `EIGENAAR` (`server.mjs:316`, namen niet overgenomen; `server.mjs:516`). De server luistert alleen op `127.0.0.1` (`server.mjs:1792`). Het tweede slot van de eigenaar geldt niet lokaal (`eigenaarslot/slot.mjs:111`); de paden van dat slot bestaan lokaal niet (`server.mjs:1517`). `ik.access` is lokaal `false` (`server.mjs:524`).
- **Gegevens:** leest `gebruiker`.
- **Toets:** `toets.mjs:2744-2745`; `eigenaarslot/toets.mjs:202` (een tunnel naar 127.0.0.1 is niet lokaal).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `LOKAAL`, `CF_KOPPEN` | `server.mjs:323`, `server.mjs:367` |
| De lokale tak in `maakWie` | `server.mjs:426` |
| De lokale tak in `gebruiker` | `server.mjs:515` |
