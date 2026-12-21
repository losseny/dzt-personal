# VRL-15 Met verlof in Wie is waar

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie nu goedgekeurde vakantie heeft, staat in Wie is waar als vrij (grijs), zonder reden.
- **Stand in v1:** flag `verlof` (true); zonder die vlag geeft de functie een lege verzameling (`verlof/routes.mjs:246`). `verlof.team` wordt hier niet gelezen `[gecontroleerd]`.
- **Wie:** de lezers van Wie is waar (module Wie is waar, `wieiswaar/routes.mjs:103`).
- **Schermen:** de kaart van Wie is waar (module Wie is waar).
- **Routes, functie of taak:** de functie `metVerlof` (`verlof/routes.mjs:244-250`), aangeroepen in `GET /api/wieiswaar` (`wieiswaar/routes.mjs:27`, `wieiswaar/routes.mjs:112`, `wieiswaar/routes.mjs:116`); de kaart zet dan `vrij` (`wieiswaar/routes.mjs:78`).
- **Regels:** alleen soort `vakantie` met stand `goedgekeurd` waarvan vandaag tussen `van` en `tot` ligt (`verlof/routes.mjs:248`). Een halve dag telt tot 12:30 als ochtend en vanaf 12:30 als middag (`verlof/routes.mjs:247-249`). Vrije uren tellen niet. Er gaat alleen een verzameling gebruiker-id's terug, geen soort of notitie (`verlof/routes.mjs:248-249`).
- **Gegevens:** leest `verlof`, `feature_flag`.
- **Toets:** `verlof/toets.mjs:167-173` (met verlof grijs, niet vóór het verlof, geen reden op de kaart).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `metVerlof` | `verlof/routes.mjs:245` |
| Aanroep en kaart | `wieiswaar/routes.mjs:112`, `wieiswaar/routes.mjs:78` |
