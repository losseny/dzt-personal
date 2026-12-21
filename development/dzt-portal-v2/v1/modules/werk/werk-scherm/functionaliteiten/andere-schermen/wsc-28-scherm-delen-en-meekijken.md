# WSC-28 Scherm delen en meekijken

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Inhoudelijk hoort dit bij de module chat-en-teambord (de route `/api/chat/:id/scherm`). Hier staat alleen wat het scherm in de schil doet.

- **Wat:** in een gesprek kan iemand zijn scherm delen; de ander kijkt mee in een venster over het hele scherm. Alleen kijken, geen bediening. Het beeld gaat rechtstreeks tussen de twee browsers.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** de deelnemers aan het gesprek; wie deelt, kiest in de browser zelf wat hij laat zien (commentaar `werk/scherm.js:4693-4696`).
- **Schermen:** de knoppen Deel je scherm, Meekijken met <naam> en Stoppen in het gesprek (`schermKnoppen`, `werk/scherm.js:4698-4708`); het venster `kijkMee` (`werk/scherm.js:4758-4770`).
- **Routes, functie of taak:** `POST /api/chat/:id/scherm` met `actie` `start`, `signaal` of `stop`; `GET /api/chat/:id/scherm?sessie=&na=` elke 1000 ms voor de signalen (`werk/scherm.js:4705`, `werk/scherm.js:4716`, `werk/scherm.js:4721`, `werk/scherm.js:4729`, `werk/scherm.js:4748`).
- **Regels:**
  - WebRTC zonder STUN- of TURN-server (`iceServers: []`): het werkt alleen als beiden op kantoor of op de VPN zitten; valt de verbinding weg, dan zegt het scherm dat en stopt het (`werk/scherm.js:4694-4695`, `werk/scherm.js:4724`, `werk/scherm.js:4749`).
  - Het beeld is 15 beelden per seconde zonder geluid (`werk/scherm.js:4746`).
  - Eén sessie per tabblad: "Je deelt of kijkt al mee." (`werk/scherm.js:4744`, `werk/scherm.js:4759`).
  - Zonder `getDisplayMedia` in de browser geen knop Deel je scherm (`werk/scherm.js:4706`).
  - Stoppen in de balk van de browser stopt ook het delen (`werk/scherm.js:4751`).
- **Gegevens:** de server houdt bij wie met wie deelde (commentaar `werk/scherm.js:4695-4696`); de tabel hoort bij de module chat-en-teambord.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]` voor het scherm (4693-4770).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schermKnoppen`, `stopScherm`, `verbind`, `deelScherm`, `kijkMee` | `werk/scherm.js:4698`, `werk/scherm.js:4709`, `werk/scherm.js:4720`, `werk/scherm.js:4743`, `werk/scherm.js:4758` |
