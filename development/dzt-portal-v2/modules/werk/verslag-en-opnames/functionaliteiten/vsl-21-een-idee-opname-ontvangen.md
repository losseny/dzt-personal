# VSL-21 Een idee-opname ontvangen

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een iPhone-opdracht stuurt een opname (AIFF of WAV); het portaal zet het bestand op schijf, maakt een rij in `idee_opname` en antwoordt meteen 202. De verwerking volgt in de ronde (VSL-24).
- **Stand in v1:** aan; geen flag (`server.mjs:1453-1458`). `[gecontroleerd]`.
- **Wie:** een toestel met een geldige, actieve sleutel in `idee_toestel`. Zonder, met een onbekende of met een ingetrokken sleutel valt het verzoek door, met hetzelfde antwoord als een route die niet bestaat (`idee/routes.mjs:4-6`, `idee/routes.mjs:31-36`).
- **Schermen:** geen scherm (de iPhone-opdracht, VSL-26).
- **Routes, functie of taak:** `POST /api/idee` vóór de identiteit (`server.mjs:1455-1458`); `toestel` en `ontvang` in `maakIdee` (`idee/routes.mjs:27-60`).
- **Regels:**
  - De sleutel staat in de kop `x-dzt-toestel` en heeft precies 43 tekens uit `A-Za-z0-9_-`; in de database alleen de SHA-256 (`idee/routes.mjs:32-34`, `migraties/971-idee.sql:2`).
  - Een databasefout bij het zoeken van de sleutel valt door, met een regel in het log (`idee/routes.mjs:34-35`).
  - Rem: hooguit 20 opnames per toestel per uur, anders 429; het tellen gebeurt in het geheugen (`idee/routes.mjs:25`, `idee/routes.mjs:28`, `idee/routes.mjs:37-39`).
  - Een kop `Origin` van een ander adres dan de host geeft 403 (`idee/routes.mjs:44-45`); de route roept `csrf` niet aan (`server.mjs:1455-1457`).
  - Hooguit `MAX_BYTES` (95 MiB), al bij `content-length` en tijdens het lezen; anders 413 (`idee/kern.mjs:10`, `idee/routes.mjs:46-49`).
  - Het formaat volgt uit de eerste bytes; alleen AIFF of AIFC (NONE, sowt, fl32) en WAV (PCM, float, extensible) met 16 of 24 bit of 32-bit float, 1 tot 8 kanalen en 8 000 tot 192 000 Hz; anders 415 (`idee/kern.mjs:12-17`, `idee/kern.mjs:30-56`).
  - Korter dan één seconde: 400 (`idee/routes.mjs:51`).
  - Het bestand heet `<uuid>.<aiff|wav>` in `MAP`; lukt de rij niet, dan gaat het bestand weg (`idee/routes.mjs:52-56`). In de rij alleen formaat, bytes, seconden en tijd; nooit tekst (`idee/routes.mjs:55`, `migraties/971-idee.sql:9`).
  - Geen bon en geen audit (`server.mjs:1453-1454`).
- **Gegevens:** leest `idee_toestel`; schrijft `idee_opname`; een bestand in `MAP` (standaard `C:/dzt-ideeen` of `DZT_IDEEEN`, `idee/routes.mjs:22`).
- **Toets:** `idee/toets.mjs:35-57` (audio lezen), `idee/toets.mjs:121` (de sleutel van het seintje opent de recorder niet), `idee/toets.mjs:124-155` (de route).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakIdee`, `toestel`, `ontvang` | `idee/routes.mjs:27`, `idee/routes.mjs:31`, `idee/routes.mjs:43` |
| `formaatVan`, `kopAudio` | `idee/kern.mjs:13`, `idee/kern.mjs:34` |
| Route vóór de identiteit | `server.mjs:1453-1458` |
