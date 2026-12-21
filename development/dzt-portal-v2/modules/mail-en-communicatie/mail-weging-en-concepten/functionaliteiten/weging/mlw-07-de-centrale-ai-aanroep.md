# MLW-07 De centrale AI-aanroep (`vraagClaudeCli`)

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één functie die de Claude-CLI start zonder gereedschap, zonder MCP-servers, zonder hooks en zonder sessie, vanuit een lege map, met de prompt via stdin. Alle denk-taken van deze module gebruiken haar; ook veel andere modules.
- **Stand in v1:** aan; geen eigen flag in deze functie. De route (abonnement, eigen sleutel, uit) komt uit `ai-route.mjs` via `metRoute` (`mail/weging.mjs:90-91`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; aangeroepen door code.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `vraagClaudeCli` (`mail/weging.mjs:86-118`), `cliTekst` (`mail/weging.mjs:73-79`), `vindClaude` (`mail/weging.mjs:66-70`).
- **Regels:** het pad van de CLI uit `CLAUDE_BIN` of de standaardmap (`mail/weging.mjs:66-70`); de opties `--tools ''`, een lege MCP-config, alle hooks uit, geen sessie, uitvoer als JSON (`mail/weging.mjs:93-94`); standaard model `haiku` en een tijdslimiet van 4 minuten (`mail/weging.mjs:86`); uitvoer boven 2.000.000 tekens stopt het proces (`mail/weging.mjs:97`); bij een fout alleen een vaste code (`weging_timeout`, `weging_cli_ontbreekt`, `weging_<soort>`, `weging_cli_fout`), nooit de melding van de CLI (`mail/weging.mjs:96`, `mail/weging.mjs:99`, `mail/weging.mjs:102-108`); het privacyfilter (`filterStap`) zet de prompt om en het antwoord terug (`mail/weging.mjs:83-89`, `mail/weging.mjs:111`); tokens en kosten per taak via `telModel` (`mail/weging.mjs:92`, `mail/weging.mjs:110-112`).
- **Gegevens:** geen tabel.
- **Toets:** `mail/toets.mjs:656` gebruikt een nep-model; de CLI zelf: geen toets gevonden in de gelezen kopregels.
- **Zekerheid:** `[gecontroleerd]` voor `mail/weging.mjs`; `ai-route.mjs`, `privacyfilter.mjs` en `telModel` zijn hier niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vraagClaudeCli`, `cliTekst`, `vindClaude` | `mail/weging.mjs:86`, `mail/weging.mjs:73`, `mail/weging.mjs:66` |
| `metRoute`, `modelVoor`, `foutSoort`, `filterStap`, `telModel` | `ai-route.mjs`, `privacyfilter.mjs`, `achtergrond.mjs` |
