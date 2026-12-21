# VND-12 Het scherm Open in Command

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één lijst met de groepen van Open en de chat met Chief ernaast of eronder. Een tik maakt de zaak het onderwerp in de chat; vegen naar rechts doet wat de server in `veeg` zette, pas na 5 seconden zonder Ongedaan.
- **Stand in v1:** doorgestuurd. Op het portaal gaan `#open` en `#vandaag` naar `/` (`app.js:117`, `app.js:389-390`); op `app.` gaat de eigenaar naar het portaal (`app.js:125-138`). Het scherm staat nog in de code (`app.js:7659`) en tekent ook in het blad van het startscherm (`app.js:7334`).
- **Wie:** de eigenaar; het chatdeel alleen voor `isEigenaar()` (`app.js:7667`).
- **Schermen:** `#open` (`app.js:368`), het blad op `#vandaag`.
- **Routes, functie of taak:** `GET /api/open` en `GET /api/open?vers=1` na een veeg; veeg op todo `POST /api/todo`, op mail de Klaar-route van DZT Mail, op een ketenstap afvinken (`app.js:7806-7830`); Laat `POST /api/open { laat }` (`app.js:7809`); Later `POST /api/open { rust }` (`app.js:7735`).
- **Regels:**
  - Eerst uit de lokale kopie (inert), dan vers; een kopie van een andere dag of met een niet gelezen bron tekent niet (`app.js:7661`, `app.js:7681-7683`).
  - Wat niet gelezen is, staat erbij in woorden (`app.js:7656`, `app.js:7681`).
  - Offline: een rij waarvan de Klaar in de wachtrij staat, valt weg (`app.js:7647-7654`). `/api/open?vers` komt niet in de kopie (`app.js:7646`).
  - Eén wachtende afvinking tegelijk; met het toetsenbord 20 seconden (`app.js:7693-7700`).
  - Een concepten-rij naar de stapel, vers geteld (`app.js:7688-7690`).
  - Het getal Nu gaat naar het menu (`app.js:7783`).
- **Gegevens:** IndexedDB-kopie van `/api/open` op het toestel.
- **Toets:** `vandaag/toets.mjs:76` (offline-overlay).
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels; `app.js:7700-7833` niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonOpen`, `openZonderWachtend`, `OPEN_NIET` | `app.js:7636-7833` |
| `zaakKlaar` | `app.js:7806` |
| `portaalPlek`, `doelOpPortaal` | `app.js:117`, `app.js:125` |
