# HOM-28 Geld op Home

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een paneel met drie regels over geld en een regel met wat ontbreekt voor de prognose. De inhoud hoort bij Financiën en is hier niet overgenomen.
- **Stand in v1:** aan (`portaal/portaal.js:177-192`). `[gecontroleerd]`.
- **Wie:** De eigenaar met de rustige Home; het commentaar zegt dat de route alleen de eigenaar iets geeft (`portaal/portaal.js:178-179`).
- **Schermen:** Home, rechterkolom; elke regel gaat naar `/sales#geld`.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/financienkort` (`portaal/portaal.js:180`).
- **Regels:** Zonder het veld `vooruit` staat er hooguit één smalle regel met de zin van de route (`portaal/portaal.js:182`). De bron van een bedrag staat als tooltip (`portaal/portaal.js:184`).
- **Gegevens:** Leest via een route van Financiën; schrijft niets.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`; de route is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok in `eigenaarBlokken` | `portaal/portaal.js:180-192` |
