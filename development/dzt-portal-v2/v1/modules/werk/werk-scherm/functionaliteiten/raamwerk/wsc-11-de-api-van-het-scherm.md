# WSC-11 De api van het scherm: time-out, sleutel en aanmelding

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk verzoek van de schil naar de server gaat door één functie `api`. Die zet een time-out, geeft een wijziging een sleutel tegen dubbel uitvoeren, valt bij geen verbinding terug op de kopie of de wachtrij en herkent een verlopen aanmelding.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen.
- **Schermen:** alle.
- **Routes, functie of taak:** `api` (`werk/scherm.js:70-106`), met `OFFLINE.bijNetwerkfout` en `OFFLINE.bijAntwoord` (`werk/offline.js:97-107`).
- **Regels:**
  - De time-out is 20000 ms, of de waarde `wacht` van de aanroep; een GET waarvan een kopie bestaat, wacht hooguit 8000 ms (`werk/scherm.js:70`, `werk/scherm.js:81`).
  - Elke wijziging (geen GET) krijgt de kop `idempotency-key`. Na een time-out of netwerkfout bewaart `onzeker` de sleutel bij methode, pad en body, zodat een tweede tik dezelfde sleutel stuurt; alleen een JSON-antwoord dat geen 5xx, 408 of 429 is, laat hem vervallen (`werk/scherm.js:69`, `werk/scherm.js:72-73`, `werk/scherm.js:85`, `werk/scherm.js:95`). De sleutels staan alleen in het geheugen (`werk/scherm.js:68`).
  - `redirect: 'manual'`: een omleiding van Access is geen netwerkfout (`werk/scherm.js:64`, `werk/scherm.js:80`).
  - Een antwoord 502 tot 530 zonder JSON telt als geen netwerk (`werk/scherm.js:82-83`).
  - Bij geen netwerk: een GET valt terug op de kopie als die er is of het toestel offline is; een wijziging van een van de vijf soorten gaat in de wachtrij; anders "Offline: kan alleen met verbinding" of de time-outmelding (`werk/scherm.js:77`, `werk/scherm.js:86-90`, `werk/offline.js:103-107`).
  - Weigert de wachtrij (een login of wachtwoord), dan na een time-out de time-outmelding (`werk/scherm.js:89`).
  - Aanmelding verlopen (omleiding, of 401 of 403 zonder JSON op een wijziging die mag wachten): een GET met kopie toont de kopie, een wijziging die mag wachten gaat de rij in, anders "Je aanmelding is verlopen"; de balk toont dan "Log opnieuw in" (`werk/scherm.js:92-99`, `werk/offline.js:97-101`).
  - Een 403 met JSON op `GET /api/ik` roept `dztOffline.opSlot` aan: de kopieën van het toestel gaan weg (`werk/scherm.js:101-102`).
  - Een geslaagde GET ververst de kopie als het pad er een heeft (`werk/scherm.js:104`, `werk/offline.js:275-278`).
  - De eerste aanroep wacht tot bekend is welke paden een kopie hebben (`werk/scherm.js:71`, `werk/offline.js:165`).
- **Gegevens:** IndexedDB `kopie` en `uit`; op de server `command_receipt` via `muteer` (`server.mjs:1134-1139`).
- **Toets:** `werk/toets-offline.mjs:121-129`, `werk/toets-offline.mjs:136-139`, `werk/toets-offline.mjs:178-183`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `api`, `onzeker`, `offlineFout` | `werk/scherm.js:70`, `werk/scherm.js:69`, `werk/scherm.js:65` |
| `bijAntwoord`, `bijNetwerkfout` | `werk/offline.js:97`, `werk/offline.js:103` |
| `muteer` (de sleutel op de server) | `server.mjs:1134` |
