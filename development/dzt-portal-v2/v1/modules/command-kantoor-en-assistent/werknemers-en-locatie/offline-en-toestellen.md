# Werknemers en locatie: offline en toestellen

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Op de werkplek (de hook)

- De sleutel staat leesbaar in `~/.claude/werkplek-sleutel`; het commentaar noemt dit een bewuste keuze, omdat de sleutel alleen een sessie-stand kan zetten en intrekbaar is (`werknemers/hook.mjs:11-13`).
- Een andere werkplek leest `~/.claude/werkplek.json` met `url`, `cf_id` en `cf_secret` (`werknemers/hook.mjs:85-87`).
- Geen wachtrij: lukt het versturen niet binnen 2000 ms, dan gaat het sein verloren en stopt de hook stil (`werknemers/hook.mjs:93`, `werknemers/hook.mjs:96-98`). Het volgende sein zet de stand weer (`werknemers/kern.mjs:80-96`).

## Op het toestel (het seintje)

- Het toestel bewaart de sleutel voor de kop `X-DZT-Toestel`; het script zegt die in een wachtwoordbeheer te zetten (`scripts/locatie.mjs:33-34`). Hoe het toestel de seintjes stuurt staat buiten de repo `[onbekend]`.
- Geen wachtrij op de server: een seintje dat niet aankomt, telt niet. Een gemist `-in` of `-uit` laat de stand staan tot het volgende seintje of tot hij na 24 uur vervalt (`locatie/kern.mjs:31`, `locatie/kern.mjs:37-41`).

## In de browser

- `locatie/scherm.js` staat in `VOORAF` van de servicewerker van Command, zodat het script offline geladen kan worden (`sw.js:12`).
- `/api/aanwezig` staat in `NIET_LOKAAL` en komt niet in de kopie op het toestel; offline is er geen chip (`locatie/scherm.js:6`, `locatie/scherm.js:24`).
- Het scherm Werknemers heeft geen offline kopie; na een fout probeert het opnieuw met een langere pauze (`portaal/portaal.js:1833`).
