# CHT-14 Meekijken: de signalen tussen twee browsers

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server geeft de verbindingssignalen (offer, answer, ice) door tussen deler en kijker; daarna gaat het beeld rechtstreeks tussen de twee browsers en ziet de kijker het scherm over het hele venster.
- **Stand in v1:** achter de flag `scherm.delen` (false), zoals CHT-13.
- **Wie:** de deler en de kijker van de sessie (`chat/routes.mjs:111`, `chat/routes.mjs:135`).
- **Schermen:** het venster "Je kijkt mee met <naam>" met een video en Stoppen (`kijkMee`, `werk/scherm.js:4758-4770`); de verbinding (`verbind`, `werk/scherm.js:4720-4742`).
- **Routes, functie of taak:** `POST /api/chat/:id/scherm` met `{ actie: 'signaal', sessie, soort, data }` (`chat/routes.mjs:145-158`); `GET /api/chat/:id/scherm?sessie=<id>&na=<n>` (`chat/routes.mjs:109-115`).
- **Regels:**
  - De signalen staan alleen in het geheugen van het proces (`signalen`, `chat/routes.mjs:49`); na een herstart begint het delen opnieuw (`chat/routes.mjs:18-19`).
  - Een signaal kan alleen bij een open of gestarte sessie, anders 409 (`chat/routes.mjs:146`).
  - `soort` is `offer`, `answer` of `ice`; `data` is tekst van 1 tot 20000 tekens (`chat/routes.mjs:20`, `chat/routes.mjs:147`).
  - `offer` alleen van de deler, `answer` alleen van de kijker, anders 403 (`chat/routes.mjs:148-150`).
  - Hooguit `MAX_SIGNALEN` (200) per sessie, daarna 429 (`chat/routes.mjs:20`, `chat/routes.mjs:152`).
  - Het eerste `answer` zet een open sessie op `gestart` met audit `scherm.kijk` (`chat/routes.mjs:154-157`).
  - `GET` geeft alleen de signalen van de ander na `n`, plus de uitkomst (`chat/routes.mjs:114-115`).
  - Het scherm vraagt elke 1000 ms de signalen op en stopt als de uitkomst niet meer open of gestart is (`werk/scherm.js:4725-4740`).
  - De verbinding gebruikt geen STUN- of TURN-server (`iceServers: []`); volgens het commentaar werkt het alleen als beide op kantoor of op de VPN zitten (`werk/scherm.js:4694-4695`, `werk/scherm.js:4749`, `werk/scherm.js:4766`). Bij een mislukte verbinding meldt het scherm dat (`werk/scherm.js:4724`).
  - De video van de kijker staat zonder geluid (`werk/scherm.js:4761`).
- **Gegevens:** schrijft `scherm_sessie` (`gestart`), `audit_event`; de signalen staan in geen tabel.
- **Toets:** `chat/toets.mjs:115` (wie mag welk signaal, grens van `data`), `chat/toets.mjs:122` (alleen signalen van de ander), `chat/toets.mjs:127` (gestart).
- **Zekerheid:** `[gecontroleerd]` voor de server; of het meekijken in de praktijk verbinding maakt, is `[onbekend]` (afhankelijk van het netwerk).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `signalen`, `SIGNAAL_SOORT`, `MAX_SIGNALEN` | `chat/routes.mjs:49`, `chat/routes.mjs:20` |
| `verbind`, `kijkMee` | `werk/scherm.js:4720`, `werk/scherm.js:4758` |
