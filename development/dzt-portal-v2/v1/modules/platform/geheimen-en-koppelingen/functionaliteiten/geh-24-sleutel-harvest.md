# GEH-24 De sleutel van Harvest vastleggen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script vraagt het token en het account-id van Harvest, beproeft ze bij Harvest en bewaart ze als twee geheimen.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:harvest` (`package.json:9`); ook een stap van `npm run eerste-keer` (`package.json:6`). Het script `sleutel-harvest.mjs`.
- **Regels:** Het token wordt onzichtbaar gevraagd en het account-id zichtbaar (`sleutel-harvest.mjs:15-16`). Een leeg token of een account-id dat geen getal is: niets bewaard (`sleutel-harvest.mjs:17`). Het script vraagt `/v2/users/me` op bij `api.harvestapp.com` (`sleutel-harvest.mjs:19-21`); in de kop `user-agent` staat een e-mailadres (`sleutel-harvest.mjs:20`; niet overgenomen). Een weigering of geen verbinding: niets bewaard (`sleutel-harvest.mjs:22`). Daarna twee geheimen; mislukt het bewaren, dan stopt het (`sleutel-harvest.mjs:23-26`).
- **Gegevens:** schrijft de geheimen `harvest-token` en `harvest-account`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-harvest.mjs:14` |
