# VSL-12 Een stemnotitie ontvangen

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de laptop stuurt de uitgeschreven tekst; het portaal zet hem in de wachtrij `stem_notitie` en start meteen een verwerkingsronde (VSL-15).
- **Stand in v1:** aan; geen flag (`server.mjs:1465-1472`). `[gecontroleerd]`.
- **Wie:** een laptop met een geldige, actieve sleutel in `stem_toestel`. Zonder of met een onbekende sleutel valt het verzoek door naar de gewone stroom, met hetzelfde antwoord als een route die niet bestaat; een ingetrokken sleutel krijgt 403 (`stemnotitie/routes.mjs:4-6`, `server.mjs:1468-1469`).
- **Schermen:** geen scherm (laptopapp, VSL-10).
- **Routes, functie of taak:** `POST /api/stemnotitie` vóór de identiteit (`server.mjs:1467-1470`); `toestel` en `ontvang` in `maakStemnotitie` (`stemnotitie/routes.mjs:26-56`).
- **Regels:**
  - De sleutel staat in de kop `x-dzt-toestel` en heeft precies 43 tekens uit `A-Za-z0-9_-`; in de database staat alleen de SHA-256 (`stemnotitie/routes.mjs:27-30`, `locatie/kern.mjs:58`, `migraties/1040-stemnotitie.sql:5`).
  - Een databasefout bij het zoeken van de sleutel geeft 503 met een code in het log (`stemnotitie/routes.mjs:29-31`).
  - Rem: hooguit 120 verzoeken per toestel per uur, anders 429; het tellen gebeurt in het geheugen (`stemnotitie/routes.mjs:16`, `stemnotitie/routes.mjs:23`, `stemnotitie/routes.mjs:34-36`).
  - `laatst_gezien` wordt hooguit eens per minuut geschreven (`stemnotitie/routes.mjs:37-38`).
  - CSRF-controle en een lichaam van hooguit 96 KB (`server.mjs:1470`).
  - `uuid` moet een uuid zijn; `tekst` 3 tot 20 000 tekens; `op` leeg of een ISO-tijdstip (`stemnotitie/routes.mjs:43-45`, `stemnotitie/kern.mjs:19`).
  - Dezelfde uuid nog eens: geen tweede rij, antwoord met `bestond: true`; hoort die uuid bij een ander toestel, dan 409 (`stemnotitie/routes.mjs:46-52`).
  - Een nieuwe rij krijgt audit `stem.ontvangen` met alleen het toestel-id en roept `naOntvangst` aan (`stemnotitie/routes.mjs:53-54`), dat is `stemNu` (`server.mjs:1100`). Antwoord 202 (`server.mjs:1470`).
- **Gegevens:** leest en schrijft `stem_toestel`; schrijft `stem_notitie`, `audit_event`.
- **Toets:** `stemnotitie/toets.mjs:99` (ingetrokken 403, geen of onbekende sleutel), `stemnotitie/toets.mjs:107` (doorlooptijd met het nepmodel).
- **Zekerheid:** `[gecontroleerd]`. De Cloudflare Access-regel voor het pad `api/stemnotitie` ligt buiten de code (`stemnotitie/laptop/LEESMIJ.md:19-21`) `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakStemnotitie`, `toestel`, `ontvang` | `stemnotitie/routes.mjs:22`, `stemnotitie/routes.mjs:26`, `stemnotitie/routes.mjs:42` |
| Route vóór de identiteit | `server.mjs:1465-1472` |
| `stemNu` | `server.mjs:1091-1099` |
