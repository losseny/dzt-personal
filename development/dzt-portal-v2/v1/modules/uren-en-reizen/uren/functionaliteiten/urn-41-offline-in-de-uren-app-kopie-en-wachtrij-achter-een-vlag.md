# URN-41 Offline in de Uren-app: kopie en wachtrij (achter een vlag)

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder verbinding tekent Mijn week met de laatst bewaarde antwoorden; een geschreven of aangepast stuk en een Nee op een voorstel wachten op het toestel en gaan weg zodra er verbinding is. De schil opent ook zonder verbinding.
- **Stand in v1:** achter de flag `uren.offline`, beginwaarde false (`migraties/1188-uren-offline.sql:6`); voor anderen dan de eigenaar ook achter `uren.offline.team`, beginwaarde false (`migraties/1188-uren-offline.sql:7`). De controle staat op `urenapp/routes.mjs:52` en `urenapp/routes.mjs:341`; het toestel volgt het antwoord van de server en houdt zonder antwoord de stand die het al wist (`urenapp/urenapp.js:1687-1690`). `[gecontroleerd]`; de stand van de flags in productie is `[onbekend]`.
- **Wie:** met `uren.offline` aan en `uren.offline.team` uit alleen de eigenaar (`urenapp/routes.mjs:52`).
- **Schermen:** Uren-app: de kaart bovenaan Mijn week (`offlineKaart`, `urenapp/urenapp.js:189-206`) en regels in het venster van de dag (`urenapp/urenapp.js:507-508`).
- **Routes, functie of taak:** `GET /api/urenoffline` (`urenapp/routes.mjs:341`); de wachtrij speelt `POST /api/urenstuk` en `POST /api/urenvoorstel` af met de koppen `idempotency-key` en `x-dzt-als` (`urenapp/offline.js:163`).
- **Regels:** zie [offline en toestellen](../offline-en-toestellen.md).
- **Gegevens:** `localStorage` op het toestel onder `uren.off.`; de caches `dzt-uren-1` en `dzt-uren-aan`; op de server alleen `command_receipt`.
- **Toets:** `urenapp/toets.mjs:629-845`, `urenapp/toets.mjs:267`, `urenapp/toets.mjs:51`.
- **Zekerheid:** `[gecontroleerd]`; `dztOffline` (`dzt-schil.js`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakUrenOffline`, `speel`, `uitslag`, `ontdoe`, `api`, `offlineKaart`, de `fetch`-afhandeling van de werker, `muteer` (kop `x-dzt-als`) | `urenapp/offline.js:22`, `urenapp/offline.js:143`, `urenapp/offline.js:44`, `urenapp/offline.js:35`, `urenapp/urenapp.js:32`, `urenapp/urenapp.js:189`, `urenapp/sw.js:28`, `server.mjs:1144` |
