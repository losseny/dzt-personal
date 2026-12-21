# NOT-30 Vaste uuid voor de notitie bij een meeting en de voorbereiding

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de notitie bij een agenda-item en de voorbereidingsnotitie van een meeting krijgen elk een vaste `uuid`, afgeleid van het id van de afspraak. Zo vinden andere modules die notitie terug en geeft dezelfde `uuid` bij `POST /api/notities` dezelfde notitie.
- **Stand in v1:** aan; gebruikt door andere modules (`uren.mjs:11`, `vandaag/doorzet.mjs:24`, `kantoor/routes.mjs:18`, `dag/routes.mjs:31`).
- **Wie:** geen gebruiker; functies voor andere modules.
- **Schermen:** geen.
- **Routes, functie of taak:** `meetingUuid` en `voorbereidingUuid` (`notities.mjs:34-40`).
- **Regels:** SHA-256 van `<soort>:<eventId>`, opgemaakt als uuid met versie 5 en variant 8 (`notities.mjs:34-37`). De soorten zijn `meeting` en `voorbereiding`, zodat beide notities los van elkaar staan (`notities.mjs:38-40`). De bestaande-uuid-regel van `POST /api/notities` geeft een ander dan de maker 409 (`notities.mjs:277`).
- **Gegevens:** geen eigen.
- **Toets:** `dag/toets.mjs:505`, `kantoor/toets-werkwoord.mjs:9` (import; niet gelezen).
- **Zekerheid:** `[gecontroleerd]` voor de functies; het gebruik in de andere modules is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uuidVan`, `meetingUuid`, `voorbereidingUuid` | `notities.mjs:34`, `notities.mjs:38`, `notities.mjs:40` |
