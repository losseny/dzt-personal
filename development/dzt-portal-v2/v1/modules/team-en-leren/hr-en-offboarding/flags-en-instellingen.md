# HR en offboarding: vlaggen en instellingen

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Vlaggen

Geen. De bestanden van `hr/` en `offboarding/` lezen geen `feature_flag` en roepen geen `vlag(` aan. HR en Offboarding staan voor de eigenaar altijd aan (`server.mjs:669`, `dzt-schil.js:687`, `dzt-schil.js:690`).

## Instellingen en geheimen

| Sleutel | Wat | Vindplaats |
|---|---|---|
| `instelling` `offboarding` | Het model van de laatste geslaagde lezing, het tijdstip en de laatste fout | `offboarding/routes.mjs:19` |
| geheim `notion-cc` | De Notion-sleutel waarmee Offboarding leest en het vinkje schrijft (waarde niet overgenomen) | `server.mjs:1719-1721`, `server.mjs:995` |
| `EIGENAAR` | Het e-mailadres van de eigenaar, hard in de code (niet overgenomen) | `server.mjs:316` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Naam van een medewerker | 2 tot 120 tekens | `hr/kern.mjs:33` |
| E-mail, functie, notitie | 200, 200, 20000 tekens | `hr/kern.mjs:35`, `hr/kern.mjs:38-39` |
| Contracturen per week | 60 tot 3600 minuten | `hr/kern.mjs:44` |
| Verlofrecht per jaar | 0 tot 200000 minuten | `hr/kern.mjs:45` |
| Titel en tekst van een item | 2 tot 300, tot 50000 tekens | `hr/kern.mjs:80-81` |
| Bestand | 7000000 bytes; PDF, JPG, PNG, WEBP, docx; naam tot 200 tekens | `hr/kern.mjs:15-16`, `hr/kern.mjs:64` |
| Invoer voor een item met bestand | 9500000 bytes | `server.mjs:1621` |
| Venster van de cijfers | 28 dagen (vandaag min 27, tot en met gisteren) | `hr/cijfers.mjs:20`, `hr/cijfers.mjs:44` |
| Op tijd ingediend | voor maandag 12:00 na de week | `hr/cijfers.mjs:53` |
| Plus en min per maand | hooguit 12 maanden | `hr/cijfers.mjs:93` |
| Notitie in `hr_lezen` zonder id | eerste 300 tekens | `mcp-tools.mjs:664` |
| Notion lezen | blokken per 100, tot 3 lagen diep, hooguit 20 pagina's | `offboarding/routes.mjs:19`, `offboarding/routes.mjs:30` |
| Laatste werkdag als de pagina hem niet noemt | 30 november 2026 | `offboarding/kern.mjs:19` |
| Deadlines | 6 november 2026, 15 november 2026 en de laatste werkdag | `offboarding/kern.mjs:28-32` |
| Oranje | van donderdag tot en met zondag, meer dan de helft open | `offboarding/kern.mjs:175-176` |
| Vandaag | hooguit drie open taken | `offboarding/kern.mjs:184` |
| Geen nieuwe vanzelf-lezing na een mislukte | 5 minuten | `offboarding/routes.mjs:85` |
| Foutcode in de bewaarde fout | 40 tekens | `offboarding/routes.mjs:58` |
| Wachten op verversen in het scherm | 40000 ms | `offboarding/scherm.js:152` |
| Logboek zichtbaar | vijf regels, de rest onder Alles | `offboarding/scherm.js:142-143` |
| Melding met Ongedaan bij weghalen (HR) | 10000 ms | `portaal/portaal.js:2708` |

## Wat op het toestel staat

- Niets van HR of Offboarding in de lokale kopie: `portaal/portaal.js:12`, `offboarding/scherm.js:5`.
- De laatst gekozen HR-map in `sessionStorage` (sleutel `hr-map`), alleen de naam van de map (`portaal/portaal.js:2650`, `portaal/portaal.js:2658`).
