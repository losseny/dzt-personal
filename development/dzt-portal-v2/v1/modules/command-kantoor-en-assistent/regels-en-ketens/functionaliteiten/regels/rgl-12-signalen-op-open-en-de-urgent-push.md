# RGL-12 Signalen op Open en de urgent-push

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de open treffers staan als rijen in de groep Signalen op Open, urgent eerst en dan de oudste. Een urgente rij (rang 0) neemt de bestaande urgent-push mee als melding. Een tik opent de link van het signaal.
- **Stand in v1:** aan onder de flag `regels`; met de flag uit geeft de lezer niets (dus ook geen push) (`regels/routes.mjs:96-98`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar: de lezer wordt alleen meegegeven als `isFitEigenaar` (`server.mjs:631-632`, `fit/routes.mjs:17`). De agent krijgt geen signalen: Open haalt rijen van soort `regel` weg voor `ik.agent` (`vandaag/open.mjs:679-685`).
- **Schermen:** Open in Command (`app.js:7747`): een https-link opent in een nieuw venster, een `#`-link binnen de app, anders `#vandaag`. De groep heet Signalen (`vandaag/open.mjs:256-257`).
- **Routes, functie of taak:** `leesRegelRijen` (`regels/routes.mjs:97-98`), `regelRijen` (`regels/kern.mjs:191-192`); de route van Open is van de module Vandaag en dag.
- **Regels:**
  - Een rij krijgt `soort: 'regel'`, `rang` 0 bij urgent en anders 1, `versie` = `keer` en een veeg `Klaar` met `ref.regel` (`regels/kern.mjs:191-192`).
  - De urgent-push telt rijen met rang 0 en soort `regel` mee (`meldingen/bundel.mjs:50`). De grenzen van die push (hooguit vijf per dag, stille uren en andere) staan in het commentaar `regels/kern.mjs:8-9` en worden in `meldingen/` afgedwongen `[alleen documentatie]` voor deze module.
  - Per `keer` één melding (commentaar `regels/kern.mjs:190`, `migraties/1042-regels.sql:4`).
- **Gegevens:** leest `regel_treffer` (stand `open`).
- **Toets:** `regels/toets.mjs:124` (rijen op Open en de urgent-push), `vandaag/toets.mjs:911`.
- **Zekerheid:** `[gecontroleerd]` voor de rijen; de push zelf `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesRegelRijen`, `regelRijen` | `regels/routes.mjs:97`, `regels/kern.mjs:191` |
| De lezer voor Open | `server.mjs:631-632` |
| De tik op een signaal | `app.js:7747` |
