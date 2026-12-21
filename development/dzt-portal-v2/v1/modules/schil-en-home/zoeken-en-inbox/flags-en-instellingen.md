# Zoeken en inbox: flags en instellingen

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

De module heeft geen eigen flag. Zij leest drie flags van andere modules:

| Sleutel | Wat hij hier aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `werk` | Zoeken: de bronnen projecttaken en tickets. Eigen todo's: de knop Project en de route naar een project | uit | `zoek/zoek.mjs:171`, `zoek/zoek.mjs:177`, `eigentodo/routes.mjs:30`, `eigentodo/routes.mjs:55`; `migraties/1020-werk.sql:135` |
| `learning` | Zoeken: de bron kennisbank (samen met `learning.kennis`) | uit | `zoek/zoek.mjs:171`, `zoek/zoek.mjs:179`; `migraties/961-learning.sql:189` |
| `learning.kennis` | Zoeken: de bron kennisbank (samen met `learning`) | aan | `zoek/zoek.mjs:171`, `zoek/zoek.mjs:179`; `migraties/1008-kennisbank.sql:21` |

De stand van deze flags in productie is niet uit de code af te lezen `[onbekend]`.

## Instellingen van de server

| Instelling | Gebruik | Vindplaats |
|---|---|---|
| `EIGENAAR` (het e-mailadres van de eigenaar) | Zoeken bepaalt ermee wie de eigenaar is | `server.mjs:1080`, `zoek/zoek.mjs:175` |
| `dzt.ik` (instelling per transactie in de database) | Wie de wijziging doet, voor `inbox_ik()` | `server.mjs:1152`, `migraties/1080-inbox.sql:21` |

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Lengte van de zoektekst | hooguit 100 tekens | `zoek/zoek.mjs:217` |
| Woorden in de zoekvraag | hooguit 6, elk hooguit 40 tekens; samen minstens 2 tekens | `zoek/zoek.mjs:69-70` |
| Treffers per module zonder filter (`PER_MODULE`) | 6 | `zoek/zoek.mjs:35` |
| Treffers van de gekozen module (`MAX_GEFILTERD`) | 50 | `zoek/zoek.mjs:36` |
| Zoekopdrachten per gebruiker per minuut (`PER_MINUUT`) | 60 | `zoek/zoek.mjs:34` |
| Deel van lange velden dat meetelt | omschrijving van een ticket 2000 tekens, notitie 20000, concept 2000, inhoud van een kennisartikel 20000 | `zoek/zoek.mjs:52-60` |
| Wachttijd na een toetsaanslag in het zoekvenster van Command | 180 milliseconden | `zoek/scherm.js:47` |
| Regels in de lijst van de inbox | hooguit 50 chat en vermeldingen plus hooguit 50 andere | `inbox/routes.mjs:17-19` |
| Bewaartermijn van een gelezen of weggeveegde regel | 30 dagen | `inbox/routes.mjs:66` |
| Een oud item of bericht meldt niets | ouder dan 2 dagen | `migraties/1080-inbox.sql:40`, `migraties/1222-mijn-gesprek.sql:28` |
| Titel, `door`, sleutel en pad van een regel | 300, 200, 80 en 60 tekens | `migraties/1080-inbox.sql:9-13`, `migraties/1105-inbox-breed.sql:13` |
| Begin van een voornaam na @ | minstens 3 letters en precies één account | `migraties/1224-noemen-begin.sql:11` |
| Verversen van het belletje | elke 60 seconden; niet binnen 20 seconden na de vorige keer | `inbox/inbox.js:428-429` |
| Tijdslimiet van de aanroepen van het belletje | 15 seconden | `inbox/inbox.js:76`, `inbox/inbox.js:96-103` |
| Vegen | begint na 10 pixels; weg voorbij 35 procent van de breedte | `inbox/inbox.js:149-150`, `inbox/inbox.js:159` |
| Teller | "99+" boven de 99 | `inbox/inbox.js:72` |
| Reactie in het venster | hooguit 4000 tekens; hooguit 6 namen na een @ | `inbox/inbox.js:188`, `inbox/inbox.js:199` |
| Tekst van een todo | 1 tot 300 tekens | `eigentodo/routes.mjs:15`, `migraties/1130-eigen-todo.sql:7` |
| Open todo's per persoon | hooguit 200 | `eigentodo/routes.mjs:37` |
| Nummer van een projecttaak zonder fase | hooguit 999 | `eigentodo/routes.mjs:63` |
| Interval van de taak `inbox-fases` | `3600e3` milliseconden | `server.mjs:2219` |

## Vaste adressen in de code

- De hosts van Projecten en Service voor links uit zoeken (`zoek/zoek.mjs:31-32`) en het adres van de kennisbank (`learning/link.mjs:3`).
- De hosts per app en het adres van de mail in het belletje (`inbox/inbox.js:14-15`, `inbox/inbox.js:109`).

## Wat de module op het toestel bewaart

- Het belletje bewaart niets; `window.name` onthoudt alleen dat het venster van Werkvelden is (`inbox/inbox.js:416`).
- Zoeken in Command bewaart niets (`zoek/scherm.js:6`).
- Home bewaart de antwoorden van `/api/inbox` en `/api/eigentodo` voor lezen zonder verbinding; zie [offline en toestellen](offline-en-toestellen.md).
