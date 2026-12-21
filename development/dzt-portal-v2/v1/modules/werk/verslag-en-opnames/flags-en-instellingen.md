# Verslag en opnames: flags en instellingen

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Vlaggen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `wispr` | De Wispr-ronde (niet de login-routes) | true | `migraties/1050-wispr.sql:11-13`, `wispr/lezer.mjs:114` |
| `verslag` | De verslagronde | true | `migraties/1056-verslag.sql:25-27`, `verslag/verslag.mjs:234` |

Stemnotities en de idee-recorder hebben geen vlag; ze hangen af van een sleutel per toestel, het model en Drive. Welke waarde de vlaggen in productie hebben, is `[onbekend]`.

## Omgevingsvariabelen en paden

| Naam | Wat | Standaard | Vindplaats |
|---|---|---|---|
| `DZT_IDEEEN` | Map voor idee-opnames op de server | `C:/dzt-ideeen` | `idee/routes.mjs:22` |
| `DZT_STEMMEN` | Map met het Whisper-model | `C:/dzt-stemmen` | `idee/spraak.mjs:17` |
| `DZT_EIGENAAR` | Op wie een nieuwe laptopsleutel komt | een vast adres (niet overgenomen) | `scripts/stemnotitie.mjs:9` |
| Geheim `uren-wispr` | De Wispr-koppeling | geen | `wispr/lezer.mjs:28` |
| `WISPR_MCP` | Het adres van de MCP-server van Wispr | `https://api.wisprflow.ai/connect/mcp` | `wispr/lezer.mjs:27` |

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Wispr: zo ver terug zoeken | 3 dagen (`TERUG_DAGEN`) | `wispr/lezer.mjs:29` |
| Wispr: meetings per vraag | 50 | `wispr/lezer.mjs:121` |
| Wispr: titel | 200 tekens | `wispr/lezer.mjs:127` |
| Wispr: termijn van een loginpoging | 600 000 ms | `wispr/lezer.mjs:80` |
| Verslag: pogingen | 6 (`POGINGEN`) | `verslag/verslag.mjs:30` |
| Verslag: wachten na een fout | `5 * 2^pogingen` minuten | `verslag/verslag.mjs:246` |
| Verslag: meetings per ronde | 2 | `verslag/verslag.mjs:233` |
| Verslag: taaknummer | stopt bij 999 | `verslag/verslag.mjs:171` |
| Verslag: titel document, taaktekst, onderwerp | 200, 500, 1000 tekens | `verslag/verslag.mjs:161`, `verslag/verslag.mjs:175`, `verslag/verslag.mjs:223` |
| Verslag: deel van de opname in de afspraak | minstens de helft | `verslag/verslag.mjs:73` |
| Stem: model, prompt-versie | `haiku`, 1 | `stemnotitie/kern.mjs:14-15` |
| Stem: drempel voor koppelen | 0,7 (`DREMPEL`) | `stemnotitie/kern.mjs:16` |
| Stem: pogingen | 3 (`MAX_POGINGEN`) | `stemnotitie/kern.mjs:17` |
| Stem: bewaartermijn gemarkeerd | 30 dagen (`BEWAAR_DAGEN`) | `stemnotitie/kern.mjs:18` |
| Stem: tekst | 3 tot 20 000 tekens (`MAX_TEKST`) | `stemnotitie/kern.mjs:19`, `stemnotitie/routes.mjs:44` |
| Stem: lichaam van het verzoek | 96 KB | `server.mjs:1470` |
| Stem: rem per toestel | 120 per uur | `stemnotitie/routes.mjs:16` |
| Stem: notities per ronde | 5 | `stemnotitie/routes.mjs:81` |
| Stem: wachten na model onbereikbaar | 1 minuut | `stemnotitie/routes.mjs:91` |
| Stem: wachten na een ongeldig antwoord | `2 * poging` minuten | `stemnotitie/routes.mjs:101` |
| Stem: opschoning telt als | minstens 60 procent van de gemaskeerde tekst | `stemnotitie/kern.mjs:122` |
| Stem: wachttijd model | 60 000 ms | `server.mjs:1768` |
| Idee: grootte | 95 MiB (`MAX_BYTES`) | `idee/kern.mjs:10` |
| Idee: rem per toestel | 20 per uur | `idee/routes.mjs:25` |
| Idee: pogingen | 3 (`MAX_POGINGEN`) | `idee/routes.mjs:24` |
| Idee: wachten na een fout | `10 * poging` minuten | `idee/routes.mjs:102` |
| Idee: kortste opname | 1 seconde | `idee/routes.mjs:51` |
| Idee: stukken voor Whisper | 20 tot 28 s, stilte onder 0,004 valt weg | `idee/kern.mjs:95` |
| Idee: uitschrijven | 30 minuten, 2 draden | `idee/spraak.mjs:20`, `idee/spraak.mjs:23` |
| Idee: uitwerken | 5 minuten | `server.mjs:2292` |
| Idee: transcript in de prompt | 20 000 tekens | `idee/kern.mjs:129` |
| Laptop: sneltoets, uitschrijven | `ctrl+alt+n`, `api` met `whisper-1`, lokaal `small`, taal `nl` | `stemnotitie/laptop/dzt_stem.py:32` |
| Laptop: wachttijden | DZT 15 s, Whisper-API 60 s | `stemnotitie/laptop/dzt_stem.py:86`, `stemnotitie/laptop/dzt_stem.py:127` |
| Laptop: uitkomst opvragen | 15 keer, elke 2 s | `stemnotitie/laptop/dzt_stem.py:196` |

## Wat op het toestel staat

Zie [offline en toestellen](offline-en-toestellen.md).
