# KNS-38 Het token voor de website opslaan en een losse ronde draaien

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script slaat het Cloudflare-token op, toont de stand (token ja of nee, aantallen per stand) en draait één ronde zonder op de server te wachten.
- **Stand in v1:** aan als script (`package.json:89`). `[gecontroleerd]`.
- **Wie:** wie op de server `npm run` kan draaien.
- **Schermen:** geen scherm (PowerShell).
- **Routes, functie of taak:** `npm run webaanvraag -- token | stand | ronde` (`scripts/webaanvraag.mjs:1-48`).
- **Regels:** `token` leest het klembord van Windows, haalt er het langste token van 30 tot 300 tekens uit, laat Cloudflare nagaan of het actief is en slaat het pas dan op als geheim `cloudflare-kv` (`scripts/webaanvraag.mjs:17-35`). Het token wordt nooit getoond (`scripts/webaanvraag.mjs:19`). `ronde` zoekt de eigenaar op een vast e-mailadres in de code (`scripts/webaanvraag.mjs:44`, adres niet overgenomen) en draait `webRonde` (`scripts/webaanvraag.mjs:45-46`).
- **Gegevens:** leest `web_aanvraag`, `gebruiker`; schrijft het geheim via `zetGeheim`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Het script staat in `scripts/`, dat volgens de indeling bij Uitrol en bewaking hoort.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tokenUit`, `klembord` | `scripts/webaanvraag.mjs:17`, `scripts/webaanvraag.mjs:20` |
