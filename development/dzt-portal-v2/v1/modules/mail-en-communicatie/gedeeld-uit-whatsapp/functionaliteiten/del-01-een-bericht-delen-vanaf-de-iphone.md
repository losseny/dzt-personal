# DEL-01 Een bericht delen vanaf de iPhone (opdracht Naar DZT)

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar deelt een tekst vanuit het deelpaneel van de iPhone met de opdracht "Naar DZT". De opdracht stuurt de tekst met een eigen toestelsleutel naar het portaal; daar komt hij als bericht in de rij voor een voorstel.
- **Stand in v1:** aan; geen flag in de code (`server.mjs:1461-1463`, `deel/routes.mjs:28-51`). `[gecontroleerd]`.
- **Wie:** een toestel met een actieve sleutel in `deel_toestel`. Er is geen identiteit van een persoon: de sleutel kan alleen een bericht neerleggen (`deel/routes.mjs:5-7`).
- **Schermen:** geen scherm in het portaal. De opdracht op de iPhone staat beschreven in `docs/deel-iphone.md:49-63` `[alleen documentatie]`.
- **Routes, functie of taak:** `POST /api/deel` (`server.mjs:1461`), met `maakDeel(...).toestel` (`deel/routes.mjs:29-38`), `maakDeel(...).ontvang` (`deel/routes.mjs:40-51`) en `tekstUit` (`deel/kern.mjs:11-29`).
- **Regels:**
  - De route staat vóór de identiteit (`server.mjs:1459-1464`). Zonder geldige sleutel valt het verzoek door naar de gewone stroom en krijgt het hetzelfde antwoord als een route die niet bestaat (`deel/routes.mjs:5-6`, `deel/routes.mjs:28`, `deel/toets.mjs:77-82`).
  - De sleutel staat in de kop `x-dzt-toestel` en moet 43 tekens `[A-Za-z0-9_-]` zijn (`deel/routes.mjs:30-31`). De server zoekt de SHA-256 ervan in `deel_toestel` met `actief` (`deel/routes.mjs:32`, `locatie/kern.mjs:58`). Een databasefout geeft alleen een regel in het log met de code en valt door (`deel/routes.mjs:32`).
  - Rem per toestel: hooguit `REM_PER_UUR` (60) berichten in het afgelopen uur, daarna 429 `te vaak` (`deel/routes.mjs:22`, `deel/routes.mjs:34-36`). De tellingen staan in het geheugen van het proces (`deel/routes.mjs:26`).
  - Een kop `Origin` moet dezelfde host hebben als het verzoek, anders 403 `vreemde herkomst`; zonder `Origin` mag het (`deel/routes.mjs:41-42`).
  - Het lichaam is hooguit `64 * 1024` bytes, anders 413 `te groot` (`deel/routes.mjs:23`, `deel/routes.mjs:45`).
  - Het lichaam mag JSON zijn met het veld `tekst`, een formulier met het veld `tekst` of platte tekst (`text/...`); anders 415 `JSON of tekst verwacht`. Ongeldige JSON of een ontbrekend veld geeft 400 (`deel/kern.mjs:10-25`).
  - De tekst wordt ontdaan van NUL-tekens, regeleinden worden `\n` en de tekst wordt getrimd; daarna 1 tot `MAX_TEKST` (10000) tekens, anders 400 (`deel/kern.mjs:8`, `deel/kern.mjs:26-27`).
  - Dezelfde tekst binnen een minuut na een eerdere wordt geen tweede bericht; het antwoord blijft 200 (`deel/routes.mjs:47-49`, `deel/toets.mjs:87`).
  - Na het bewaren wekt de route de taak `deel` (`deel/routes.mjs:50`, `achtergrond.mjs:249`). Het antwoord is 200 `{ ok: true }` (`server.mjs:1463`).
  - Geen bon, geen audit, nooit tekst in het log (`server.mjs:1460`).
  - De handleiding noemt het adres `app.dztechnologies.dev` (`docs/deel-iphone.md:11`, `docs/deel-iphone.md:56`). Op de hosts van Werk (`WERK_HOSTS`) staat `/api/deel` niet in `WERK_PAD` en geeft het slot vóór regel 1461 al 404 (`server.mjs:250`, `server.mjs:1338-1339`). Of de route op het portaal (`portal.`) bereikbaar is, is niet nagegaan `[onbekend]`.
- **Gegevens:** leest `deel_toestel`; schrijft `deelbericht` (status `wacht`).
- **Toets:** `deel/toets.mjs:12-22` (de kern), `deel/toets.mjs:69-99` (route, sleutels, rem).
- **Zekerheid:** `[gecontroleerd]`; de bereikbaarheid op het portaal en de werking van de opdracht op de iPhone zelf zijn niet in de code na te gaan.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De route vóór de identiteit | `server.mjs:1461` |
| `maakDeel` (`toestel`, `ontvang`) | `deel/routes.mjs:25` |
| `tekstUit` | `deel/kern.mjs:11` |
| `sleutelHash` | `locatie/kern.mjs:58` |
