# LRN-40 De kennisbank lezen, zoeken en filteren

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kennisbank met procedures, troubleshooting en handleidingen voor Milestone XProtect en de eigen systemen. Bovenaan de handleidingen en de Eerste hulp, daaronder zoeken op symptoom of foutmelding (Nederlands en Engels, met synoniemen) en filteren per onderdeel. Elk artikel toont status, symptoom, oplossing in het kort, stappen met plaatjes, versie, de Milestone-link en wie het laatst bijwerkte.
- **Stand in v1:** achter de flags `learning` en `learning.kennis` (beginwaarde `true`, `migraties/1008-kennisbank.sql:21-23`); beide aan nodig (`learning/kennis.mjs:357`) `[gecontroleerd]`.
- **Wie:** iedereen die is ingelogd, behalve het agent-account (`learning/kennis.mjs:357`). Geen profiel nodig: zonder leerroute opent Learning alleen de kennisbank (`learning.js:188-190`).
- **Schermen:** `#kennis` en `#kennis/<id>` (`learning.js:1103-1185`).
- **Routes, functie of taak:** `GET /api/learningkennis` (`learning/kennis.mjs:374-377`), met `lijst` (`learning/kennis.mjs:360-372`); zoeken in de schil met `kennisZoek` (`learning.js:1076-1087`).
- **Regels:**
  - De lijst geeft alle artikelen met hun volle inhoud in één antwoord, op titel gesorteerd, met de bijlagen per artikel als de flag van de bijlagen aan staat (`learning/kennis.mjs:360-372`).
  - Zoeken gebeurt in de schil: een woord in titel of symptoom telt 10, elders 3; een geverifieerd artikel krijgt 2 extra; vulwoorden tellen niet; een vaste lijst synoniemen (`learning.js:1067-1087`). Hooguit 80 treffers in beeld (`learning.js:1131-1132`).
  - Een artikel met een titel die met "Eerste hulp" begint, staat bovenaan; soort Handleiding krijgt een eigen blok (`learning.js:1056-1058`, `learning.js:1144`, `learning.js:1160-1162`).
  - Bij status Ongetest een waarschuwing om eerst met de begeleider te overleggen (`learning.js:1173`).
  - Het veld `door` gaat als naam mee (`learning/kennis.mjs:165-166`).
- **Gegevens:** leest `kennis_item`, `kennis_bijlage`, `gebruiker`.
- **Toets:** `learning/toets.mjs:895` (de kennisbank).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningkennis'`, `lijst`, `LIJST` | `learning/kennis.mjs:374`, `learning/kennis.mjs:360`, `learning/kennis.mjs:165` |
| `kennisScherm`, `kennisItem`, `kennisZoek`, `KENNIS_SYN` | `learning.js:1103`, `learning.js:1167`, `learning.js:1076`, `learning.js:1067` |
