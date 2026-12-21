# HOM-05 Tegels per module met een getal

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Tegels voor Service, Projecten, Onderweg en Learning met elk een getal; een tik opent de module.
- **Stand in v1:** aan voor het team; de eigenaar ziet ze in de oude Home niet (`portaal/portaal.js:797`) en de nieuwe Home toont tellers in plaats van tegels (`portaal/portaal.js:776-780`). `[gecontroleerd]`.
- **Wie:** Service en Projecten: `werk.gebruiken` of `werk.eigen`; Onderweg: dezelfde rechten; Learning: als `GET /api/learning?kort=1` een `zelf` geeft (`portaal/portaal.js:257-258`, `portaal/portaal.js:268`, `portaal/portaal.js:326-329`).
- **Schermen:** Home, oude skin.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/mijnwerk`, `GET /api/ontvangst`, `GET /api/learning?kort=1`.
- **Regels:** Service telt de tickets op Nu; de tegel is rood als er een met prioriteit 1 bij zit (`portaal/portaal.js:326`). Projecten telt stappen plus taken op de eigen naam (`portaal/portaal.js:287`, `portaal/portaal.js:327`). Onderweg telt regels plus losse zendingen (`portaal/portaal.js:328`). Learning telt de open stukken van het plan (`portaal/portaal.js:329`). Een tegel met het getal nul krijgt de klasse `nul` (`portaal/portaal.js:323`). Onder de tegels staat voor het team een vaste tekst over de beta (`portaal/portaal.js:798`).
- **Gegevens:** Leest via de routes van Werk, Ontvangst en Learning; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tegel`, `tegels` | `portaal/portaal.js:323`, `portaal/portaal.js:325` |
| De tellers van de nieuwe Home | `portaal/portaal.js:776-780` |
