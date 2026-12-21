# VSL-01 Wispr koppelen

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar logt eenmalig in bij Wispr Flow; daarna mag het portaal als MCP-client zijn meetings lezen. Het portaal registreert zich zelf als client bij Wispr (OAuth met PKCE, zonder clientgeheim) en bewaart client en tokens in een geheim.
- **Stand in v1:** aan; geen flag op de routes. De routes bestaan alleen als de server een `wispr`-object heeft; in productie maakt `server.mjs:1758` dat altijd (`wispr/lezer.mjs:165`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`isFitEigenaar`: `cc.eigenaar` en het e-mailadres van `EIGENAAR`), nooit het agent-account; voor ieder ander 404 (`wispr/lezer.mjs:165`, `fit/routes.mjs:17`).
- **Schermen:** Command, scherm Alles, groep Automatisering en instellingen, item Wispr koppelen dat naar `/api/wisprkoppel` linkt (`app.js:575`). Na afloop terug naar `/#notities` (`wispr/lezer.mjs:171`, `wispr/lezer.mjs:177`).
- **Routes, functie of taak:** `GET /api/wisprkoppel` (`wispr/lezer.mjs:168-172`) start de login; `GET /api/wisprterug` (`wispr/lezer.mjs:173-178`) wisselt de code in. Beide geven `{ redirect }`, dat de server als 302 stuurt (`server.mjs:1638`). Functies `koppelStart` en `koppelKlaar` in `maakWispr` (`wispr/lezer.mjs:79-93`).
- **Regels:** de terugkeer is `<basis>/api/wisprterug` (`wispr/lezer.mjs:170`). Is er al een werkende koppeling, dan gaat de gebruiker meteen terug zonder login (`wispr/lezer.mjs:84`, `wispr/lezer.mjs:171`). Een opgeslagen client met een ander terugkeeradres wordt met zijn tokens gewist, zodat Wispr een nieuwe client registreert (`wispr/lezer.mjs:81-83`). De loginpoging (state, verifier, URL) staat alleen in het geheugen en verloopt na 600 000 ms (`wispr/lezer.mjs:52`, `wispr/lezer.mjs:80`). `GET /api/wisprterug` eist een `code` (anders 400, met de tekst "Wispr gaf geen toestemming" als Wispr een `error` meegaf) en dezelfde `state` binnen de termijn (anders 400 "koppeling verlopen; begin opnieuw") (`wispr/lezer.mjs:175`, `wispr/lezer.mjs:88`). Bij de eerste koppeling wordt `sinds` gezet; latere koppelingen laten die staan (`wispr/lezer.mjs:91`). Gekoppeld betekent: het geheim bestaat en er staan tokens in; een clientregistratie zonder token telt niet (`wispr/lezer.mjs:75-77`). Het geheim heet `uren-wispr` (`wispr/lezer.mjs:28`); waarde niet overgenomen.
- **Gegevens:** geen tabel; het geheim `uren-wispr` via `geheimen.mjs` (`wispr/lezer.mjs:23`, `wispr/lezer.mjs:51-54`).
- **Toets:** `wispr/toets.mjs:97` (alleen een client is niet gekoppeld), `wispr/toets.mjs:116` (de login-routes alleen voor de eigenaar), `wispr/toets.mjs:121` (koppelen vanaf een ander adres).
- **Zekerheid:** `[gecontroleerd]`. Het verloop bij Wispr zelf (de OAuth-server) is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakWispr`, `provider`, `koppelStart`, `koppelKlaar`, `gekoppeld` | `wispr/lezer.mjs:51`, `wispr/lezer.mjs:55`, `wispr/lezer.mjs:79`, `wispr/lezer.mjs:87`, `wispr/lezer.mjs:77` |
| `maakWisprRoutes`, `poort` | `wispr/lezer.mjs:164`, `wispr/lezer.mjs:165` |
| Registratie en menu-item | `server.mjs:996`, `server.mjs:1758`, `app.js:575` |
