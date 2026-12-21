# HOM-36 De schakelaar van de persoonlijke Home zetten op de server

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een commando leest de stand van de persoonlijke Home, zet hem aan voor het account van de eigenaar of trekt hem voor elk account in.
- **Stand in v1:** aan als script (`scripts/uren.mjs:42-51`). `[gecontroleerd]`.
- **Wie:** Wie op de server het script kan draaien.
- **Schermen:** Geen scherm.
- **Routes, functie of taak:** Geen route; de opdracht `home` met `stand`, `aan` of `uit` in `scripts/uren.mjs` (`scripts/uren.mjs:42-51`).
- **Regels:** `uit` zet elke sleutel die met `home.dagproef.account:` begint op false (`scripts/uren.mjs:46`). `aan` zoekt het actieve account van de eigenaar op een e-mailadres dat hard in de code staat (`scripts/uren.mjs:45`, adres niet overgenomen) en maakt of zet de sleutel voor dat id (`scripts/uren.mjs:47-50`). Zonder dat account wordt er niets gezet (`scripts/uren.mjs:48`).
- **Gegevens:** Schrijft `feature_flag`; leest `gebruiker`.
- **Toets:** `toets.mjs:238` dekt het veld in `GET /api/ik`, niet het script.
- **Zekerheid:** `[gecontroleerd]`; van `scripts/uren.mjs` zijn alleen de regels 10-12 en 38-71 gelezen. Het script staat in de indeling bij de module uitrol-en-bewaking.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `home` | `scripts/uren.mjs:42` |
