# Declaraties: flags en instellingen

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Instellingen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `declaratie_bundel.aan` | De dagmail en het versturen van de bundel; uit is schaduw (de bundel wordt vastgelegd, er gaat niets weg). De beoordeling loopt altijd | `true` | `migraties/1321-declaratie-akkoord.sql:29-30`; gebruik `declaraties/bundel.mjs:38`, `declaraties/bundel.mjs:155`, `declaraties/bundel.mjs:168`, `declaraties/bundel.mjs:175` |
| `declaratie_bundel.fleur`, `declaratie_bundel.vcsw` | De vaste adressen van de twee ontvangers; alleen een geldig e-mailadres telt | gezet in de migratie (adressen niet overgenomen) | `migraties/1321-declaratie-akkoord.sql:30`; gebruik `declaraties/bundel.mjs:38`, `declaraties/bundel.mjs:181` |
| `declaratie_bundel.grens_cent` | De grens per persoon per dag voor vanzelf akkoord; 0 tot 100000, anders 7500 | `7500` | `migraties/1321-declaratie-akkoord.sql:30`; `declaraties/bundel.mjs:37-39` |
| `declaratie_dagmail` | De laatste dag waarop de dagmail is vastgelegd | `{}` | `migraties/1321-declaratie-akkoord.sql:31`; `declaraties/bundel.mjs:132-133` |
| `bon_opslag` | De opslag op doorbelaste bonnen in basispunten | geen rij; dan 0 | `declaraties.mjs:39`, `declaraties.mjs:147` |

De adressen, de schakelaar en de grens zijn alleen met het commando op de pc te wijzigen (DEC-24); de opslag met `PUT /api/bonopslag` (DEC-14). Geen rij in `beleid` of een andere vlag voor deze module gevonden `[gecontroleerd]` (zoeken op `declarat` in de bestanden van deze module, `server.mjs` en de migraties met `beleid`). Het beleid `reiskosten.buitenland` in `migraties/1270-reiskosten-buitenland.sql` bepaalt of er concept-bonnen ontstaan, maar hoort bij de module Ritten en reiskosten.

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Bestand | JPEG, PNG of PDF, hooguit 6 MB, op inhoud gekeurd | `declaraties.mjs:15`, `declaraties.mjs:32-34` |
| Body van `/api/declaraties` en `/api/declaraties/:id` | 9.000.000 bytes | `server.mjs:1621` |
| Omschrijving | 2 tot 300 tekens | `declaraties.mjs:21`, `migraties/019-declaraties.sql:9` |
| Toelichting | hooguit 500 tekens | `declaraties.mjs:26`, `migraties/019-declaraties.sql:14` |
| Bedrag | 1 tot 9 cijfers, groter dan 0 | `declaraties.mjs:16`, `declaraties.mjs:22` |
| Reden van een correctie | 3 tot 300 tekens | `hulp.mjs:77` |
| Opslag | 0 tot en met 10000 basispunten | `declaraties.mjs:146` |
| Begin van de bundel | `VANAF = '2026-11-17'` | `declaraties/bundel.mjs:24` |
| Periode | 17e tot en met de 16e | `declaraties/bundel.mjs:33`, `payroll/payroll.mjs:43-48` |
| Deel van een mail aan `fleur` | `DEEL_MAX = 12 * 1048576` bytes aan bestanden | `declaraties/bundel.mjs:26` |
| Delen per maand | 1 tot 50 | `migraties/1321-declaratie-akkoord.sql:16-17` |
| Reden in een bundelrij | hooguit 120 tekens | `declaraties/bundel.mjs:180`, `migraties/1321-declaratie-akkoord.sql:20` |
| Bonnen: akkoord | hooguit 300 bonnen en 24 bundelrijen | `declaraties/bundel.mjs:217`, `declaraties/bundel.mjs:220` |
| Dagmail | hooguit één per Amsterdamse dag; niet in de stille uren of de rust | `declaraties/bundel.mjs:129-134` |
| Link in de dagmail | `LINK` naar `#ritten` op het portaal | `declaraties/bundel.mjs:25` |
| Interval van de ronde | `60 * 60e3` | `server.mjs:2010` |
| Bon kleiner maken in de browser | lange zijde 1800 px, JPEG | `sales/schermen.js:42-54`, `urenapp/urenapp.js:219-231` |

## Op het toestel

Command bewaart de eigen bonnen van de laatste vier weken en wachtende verzoeken op het toestel; de Uren-app niet. Zie [offline en toestellen](offline-en-toestellen.md).
