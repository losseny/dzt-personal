# Gedeeld uit WhatsApp: flags en instellingen

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

De module heeft geen eigen flag. Ze leest twee schakelaars van Werk.

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `werk` | Samen met `werk.schrijver`: Maak ticket kan alleen als beide aan staan | Niet in deze module; zie de module `service` of `werk-scherm` `[onbekend]` | `werk/spiegel.mjs:19`, `deel/routes.mjs:113` |
| `werk.schrijver` | Idem; de overstapschakelaar van Werk | Idem `[onbekend]` | `werk/spiegel.mjs:20-22`, `deel/routes.mjs:113` |

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Tekst van een bericht | 1 tot `MAX_TEKST` = 10000 tekens | `deel/kern.mjs:8`, `deel/kern.mjs:27`; ook `migraties/1152-deel.sql:13` |
| Lichaam van `POST /api/deel` | `64 * 1024` bytes | `deel/routes.mjs:23` |
| Rem per toestel | `REM_PER_UUR` = 60 per `3600e3` ms | `deel/routes.mjs:22`, `deel/routes.mjs:34` |
| Vorm van de sleutel | 43 tekens `[A-Za-z0-9_-]` | `deel/routes.mjs:31` |
| Dubbele tekst | binnen `interval '1 minute'` | `deel/routes.mjs:49` |
| Hangen | `bezig_op` ouder dan `interval '10 minutes'` | `deel/routes.mjs:83`, `deel/routes.mjs:90` |
| Lijst open | `LIMIT 200` | `deel/routes.mjs:91` |
| Lijst afgehandeld | `LIMIT 20` | `deel/routes.mjs:93` |
| Voorstel: titel, omschrijving, waarom | 200, 2000, 300 tekens | `deel/kern.mjs:54`, `deel/kern.mjs:59`, `deel/kern.mjs:61` |
| Maak ticket: titel | 1 tot 500 tekens | `deel/routes.mjs:114` |
| Maak ticket: omschrijving | hooguit 100000 tekens | `deel/routes.mjs:115` |
| Prioriteit | 0 tot 4 | `deel/kern.mjs:60`, `deel/routes.mjs:117` |
| `fout_code` | hooguit 60 tekens | `deel/routes.mjs:71`, `migraties/1152-deel.sql:19` |
| Interval van de taak | `2 * 60e3` | `server.mjs:2307` |
| Tijd voor het model | `timeoutMs: 3 * 60e3` | `server.mjs:2308` |
| Peilen in het scherm | 4000 ms | `werk/scherm.js:945`, `werk/scherm.js:949`, `werk/scherm.js:951` |
| Melding na Maak ticket | `duur: 8000` | `werk/scherm.js:935` |
| Afgehandeld: voorbeeld van de tekst | 140 tekens | `werk/scherm.js:987` |
| Android: samengevoegde tekst | 10000 tekens | `werk/scherm.js:4975` |
| Tijd uit de wachtrij | hooguit 14 dagen terug | `server.mjs:1123` |
| Label van een toestel | 1 tot 40 tekens | `scripts/deel.mjs:12`, `migraties/1152-deel.sql:7` |
| Nieuwe sleutel | 32 willekeurige bytes, base64url | `scripts/deel.mjs:19` |

## Wat op het toestel staat

- In de Werk-app de aanpassingen in het formulier, alleen in het geheugen van de pagina (`werk/scherm.js:925`).
- In de wachtrij van Werk een bericht dat zonder verbinding is gedeeld (zie [offline-en-toestellen](offline-en-toestellen.md)).
- Op de iPhone de sleutel en de gegevens voor Cloudflare in de opdracht `[alleen documentatie]` (`docs/deel-iphone.md:6-7`, `docs/deel-iphone.md:58-61`).
