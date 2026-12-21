# PRF-23 Het sein van een bron: op kantoor of via VPN

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een ander systeem meldt per account dat iemand op de kantoorwifi zit of via VPN werkt, of dat dat niet meer zo is. Het commentaar noemt als bron DZT Pand voor de kantoorwifi en later UniFi voor VPN (`wieiswaar/routes.mjs:121`).
- **Stand in v1:** de route is aan, zonder algemene flag (`server.mjs:1434`). Een sein voor `kantoor` heeft alleen effect als de vlag `wieiswaar.wifi:<id>` van die persoon aan staat; die vlag bestaat pas nadat het beheerscript hem heeft gezet (`wieiswaar/routes.mjs:153`, `migraties/1480-wie-is-waar.sql:7`). Welke bronnen en vlaggen er in productie zijn is `[onbekend]`.
- **Wie:** een bron met een geldige sleutel in de kop `X-DZT-Bron`; geen ingelogde gebruiker (`server.mjs:1432-1434`, `wieiswaar/routes.mjs:139-143`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /api/wieiswaar/sein`, afgehandeld in de server voor de identiteit (`server.mjs:1432-1438`); `maakWieIsWaarSein` met `bron` en `zet` (`wieiswaar/routes.mjs:135-158`); `keurSein` (`wieiswaar/routes.mjs:126-133`); aangemaakt in `server.mjs:1086`.
- **Regels:** De sleutel heeft een vaste vorm van 43 tekens; zijn SHA-256 moet bij een actieve rij in `wieiswaar_bron` horen (`wieiswaar/routes.mjs:122`, `wieiswaar/routes.mjs:141-143`). Zonder geldige sleutel valt het verzoek door naar de gewone stroom, zodat het antwoord gelijk is aan dat van een route die niet bestaat (`wieiswaar/routes.mjs:138`, `server.mjs:1433`). Per bron hooguit 600 seinen per uur, bijgehouden in het geheugen van het proces; daarboven 429 (`wieiswaar/routes.mjs:31`, `wieiswaar/routes.mjs:136`, `wieiswaar/routes.mjs:144-146`). De server roept `csrf(req)` aan en leest hooguit 1024 bytes (`server.mjs:1435-1436`). Het lichaam is `{ account, soort, aan }`: account is een e-mailadres of een id, soort is `kantoor` of `vpn`, aan is waar of onwaar; iets anders geeft 400 (`wieiswaar/routes.mjs:127-132`). Het account moet in de eigen kring zitten (`wieiswaar/routes.mjs:152`). Is het account onbekend of staat bij `kantoor` zijn vlag uit, dan wordt er niets bewaard en is het antwoord toch 204 (`wieiswaar/routes.mjs:153`, `server.mjs:1437`). Bewaard wordt alleen de dag van vandaag bij ja en leeg bij nee, in één rij per persoon (`wieiswaar/routes.mjs:154-156`). De code van het sein schrijft geen bon, audit of logregel (`server.mjs:1433-1438`, `wieiswaar/routes.mjs:150-157`).
- **Gegevens:** leest `wieiswaar_bron`, `gebruiker`, `feature_flag`; schrijft `wieiswaar_stand`.
- **Toets:** `wieiswaar/toets.mjs:92`, `wieiswaar/toets.mjs:139`.
- **Zekerheid:** `[gecontroleerd]`; `csrf` en `lees` in de server zijn niet gelezen; wat de bron in de praktijk stuurt is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de afhandeling in de server | `server.mjs:1434` |
| `maakWieIsWaarSein`, `bron`, `zet`, `keurSein` | `wieiswaar/routes.mjs:135`, `wieiswaar/routes.mjs:139`, `wieiswaar/routes.mjs:150`, `wieiswaar/routes.mjs:126` |
| `bronHash`, `WIFI_VLAG`, `REM_PER_UUR` | `wieiswaar/routes.mjs:122`, `wieiswaar/routes.mjs:30`, `wieiswaar/routes.mjs:31` |
