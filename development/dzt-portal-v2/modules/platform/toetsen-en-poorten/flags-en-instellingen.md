# Toetsen en poorten: instellingen en vaste grenzen

**Module:** [Toetsen en poorten](toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft geen sleutel in `feature_flag`. Ze wordt gestuurd met omgevingsvariabelen, vlaggen op de opdrachtregel en vaste waarden in de code.

## Omgevingsvariabelen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `TOETS_SLOT` | Het pad van de map van het toetsslot | `dzt-toets-slot` in de tijdelijke map van het systeem | `toets-slot.mjs:10` |
| `TOETS_SLOT_MAX_MIN` | Hoeveel minuten een keten hooguit op het slot wacht | `120` | `toets-slot.mjs:32` |
| `UREN_TOETS_POORT` | De poort van het toetscluster | `55433` | `toetsdb.mjs:26` |
| `UREN_TOETS_CLUSTER` | De map van het toetscluster | `C:\dzt-uren-toetscluster` | `toetsdb.mjs:27` |
| `UREN_TOETS_SJABLOON` | Met de waarde `uit`: elke toetsdatabase begint leeg | niet gezet (sjabloon aan) | `toetsdb.mjs:94` |
| `UREN_PG`, `UREN_PG_EIGENAAR` | Gezet door de toets zelf op de toetsdatabase | door de toets | `toets.mjs:17-18` |
| `UREN_BACKUP_MAP`, `UREN_REGELS_MAP` | Gezet door de hoofdtoets op een tijdelijke map | door de toets | `toets.mjs:19-20` |

## Vlaggen op de opdrachtregel

| Vlag | Wat hij doet | Vindplaats |
|---|---|---|
| `--hervat` | Sla over wat op deze commit al groen was | `toets-keten.mjs:27`, `toets-keten.mjs:32-38` |
| `--vanaf <n of tekst>` | Begin bij een stap | `toets-keten.mjs:29` |
| `--alleen <tekst>` | Alleen de stappen met die tekst | `toets-keten.mjs:30` |
| `--vastleggen` bij `bouwpoort.mjs` | De nulmeting van de datums opnieuw schrijven | `bouwpoort.mjs:70` |
| `--vastleggen` bij `sql-poort.mjs` | De nulmeting van de invoegingen opnieuw schrijven | `sql-poort.mjs:114` |

## Instellingen in een bestand

| Sleutel | Wat het is | Waarde op het meetpunt | Vindplaats |
|---|---|---|---|
| `terug_vanaf` | Boven dit nummer moet een migratie een terugdraaiscript of `-- geen-terug:` hebben | `1659` | `bouwpoort.json:2`, `bouwpoort.mjs:65` |
| `datums` | Het toegestane aantal vaste datums per toetsbestand | 115 bestanden, samen 3815 (eigen telling) | `bouwpoort.json:3-119` |
| De inhoud van `sql-poort.json` | Het toegestane aantal per niet-constante invoeging per bestand | 67 bestanden, samen 204 (eigen telling) | `sql-poort.json:1-295` |
| `.nvmrc` | De versie van Node; de keten vergelijkt het eerste getal | `24.19.0` | `.nvmrc:1`, `toets-keten.mjs:19-20` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Een toetsslot zonder proces-id is een weesslot na | `30_000` ms | `toets-slot.mjs:22` |
| Wachten tussen twee pogingen op het toetsslot | `5000` ms | `toets-slot.mjs:36` |
| Verbinden met het cluster om te zien of het draait | hooguit `2000` ms | `toetsdb.mjs:33` |
| Wachten tussen twee pogingen op het slot van het cluster | `500` ms | `toetsdb.mjs:49` |
| Het slot van het cluster weghalen | na meer dan 120 pogingen als de maker niet leeft; na meer dan 1200 pogingen altijd | `toetsdb.mjs:48` |
| Wachten op het starten van het cluster | hooguit 60 keer `500` ms | `toetsdb.mjs:58` |
| Verbindingen in het cluster | `max_connections=300` | `toetsdb.mjs:56` |
| Een achtergebleven toets- of hersteldatabase gaat weg na | 3 uur (`3 * 3600e3`) | `toetsdb.mjs:105` |
| Een sjabloon gaat weg na | 24 uur (`24 * 3600e3`) | `toetsdb.mjs:111` |
| De sleutel van het sjabloon | 12 tekens | `toetsdb.mjs:68` |
| De traagste stappen in de uitvoer | 8 | `toets-keten.mjs:54` |
| De waarschuwing van de bouwpoort | 14 dagen vooruit; hooguit 6 vindplaatsen in de melding | `bouwpoort.mjs:82`, `bouwpoort.mjs:84` |
| De foutmelding van de bouwpoort bij datums | hooguit 5 datums per bestand | `bouwpoort.mjs:78` |
| Het advisory lock van de hoofdtoets | het getal `55433` | `toets.mjs:42` |

De module bewaart niets op een toestel van een gebruiker.
