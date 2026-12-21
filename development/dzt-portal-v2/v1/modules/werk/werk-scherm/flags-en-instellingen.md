# Werk-scherm: flags en instellingen

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `portaal.offline` | Mijn werk op het toestel (WSC-17); de wachtrij van Werk ook vanuit een andere module | false | `migraties/1194-portaal-offline.sql:6`, `server.mjs:664` |
| `portaal.offline.team` | Samen met `portaal.offline`: voor iedereen, niet alleen de eigenaar | false | `migraties/1194-portaal-offline.sql:7`, `server.mjs:664` |
| `portaal.offline.account:<id>` | Samen met `portaal.offline`: voor één account | geen rij (uit) | `server.mjs:663-664`, `scripts/uren.mjs:54-71` |
| `werk` | De routes van Werk; uit geeft het scherm "staat (nog) niet aan" | false | module Service, SVC-01; `werk/scherm.js:5023` |
| `werk.schrijver` | Via `ik.schrijver`: schrijven in het portaal of nog in Linear; bepaalt de tekst in Hulp | false | module Service; `werk/scherm.js:5029`, `werk/scherm.js:4791` |

Offline per project (WSC-15, WSC-18) en de servicewerker (WSC-24) hebben geen flag.

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Time-out van een verzoek | 20000 ms; 8000 ms voor een GET met kopie | `werk/scherm.js:70`, `werk/scherm.js:81` |
| Een kopie telt | 14 dagen na de laatste keer van de server | `werk/offline.js:136` |
| Waarschuwing in de balk | de laatste 3 dagen | `werk/scherm.js:120` |
| Verversen | hooguit eens per 12 uur per kopie | `werk/offline.js:218` |
| Een project met iets wachtends toch verversen | in de laatste 3 dagen | `werk/offline.js:220` |
| Versturen zolang er iets wacht | elke 30000 ms | `werk/offline.js:173` |
| Fouten van de server voor een item mislukt is | 10 | `werk/offline.js:129` |
| Time-out van een item uit de rij | 120000 ms | `werk/offline.js:316` |
| Time-out van ophalen voor kopie of verversen | 60000 ms | `werk/offline.js:318` |
| Time-out van wie er is aangemeld | 15000 ms | `werk/offline.js:344` |
| Wachttijd van de werker voor de cache | 3000 ms | `werk/sw.js:52` |
| Status die als geen netwerk telt | 502 tot 530 zonder JSON | `werk/scherm.js:83`, `werk/sw.js:53` |
| Gedeelde tekst | 10000 tekens | `werk/scherm.js:4975` |
| Melding met Ongedaan | 10000 ms | `werk/scherm.js:1721` |
| Klok van de timerkaart | elke 1000 ms, niet in een verborgen tabblad | `werk/scherm.js:286` |
| Breedte waarop de tabbalk vol is | 375 px (commentaar) | `werk/scherm.js:4950` |
| Cache van de werker | `dzt-werk-3` | `werk/sw.js:10` |

## Op het toestel

Zie [gegevens](gegevens.md): IndexedDB `dzt-werk-offline`, de cache `dzt-werk-3` en `localStorage` `werk.bordKlein`.
