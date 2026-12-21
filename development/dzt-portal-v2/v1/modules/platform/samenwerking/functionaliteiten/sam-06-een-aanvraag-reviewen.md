# SAM-06 Een aanvraag reviewen (Claude)

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de andere agent beoordeelt de aangevraagde commit met `ok` of `nee`. Bij `ok` wordt de stand `gereviewd`, bij `nee` `afgewezen` met de reden `review: nee`.
- **Stand in v1:** gebouwd (`scripts/codex.mjs:52-60`). `[gecontroleerd]`.
- **Wie:** wie het script draait zonder `DZT_AGENT=codex` in de omgeving (`scripts/codex.mjs:54`).
- **Schermen:** geen scherm; `npm run codex -- review <id> ok|nee` (`scripts/codex.mjs:5`).
- **Routes, functie of taak:** `scripts/codex.mjs:52-60` (module uitrol-en-bewaking).
- **Regels:** met `DZT_AGENT=codex` weigert de opdracht (`scripts/codex.mjs:54`); het commentaar erboven zegt dat Codex op dezelfde pc de omgeving ook leeg kan zetten en dat de klik via Access het echte slot is (`scripts/codex.mjs:53`). Alleen een aanvraag in de stand `aangevraagd` (`scripts/codex.mjs:56`, `scripts/codex.mjs:58`). Staat de branch niet meer op de aangevraagde commit, dan weigert hij (`scripts/codex.mjs:57`). De review zelf (het lezen van de diff) doet het script niet: het legt alleen de uitkomst vast.
- **Gegevens:** schrijft `codex_publicatie` (`stand`, `review_op`, `reden`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `review` | `scripts/codex.mjs:52` |
| De afspraak | `AGENTS.md:108-109` |
