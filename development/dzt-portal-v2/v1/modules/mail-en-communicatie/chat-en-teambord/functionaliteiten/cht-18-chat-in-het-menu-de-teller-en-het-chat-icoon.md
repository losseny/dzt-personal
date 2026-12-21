# CHT-18 Chat in het menu, de teller en het chat-icoon

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de gedeelde schil van het portaal staat Chat in het menu met het aantal ongelezen berichten; in de kopbalk staat een chat-icoon in de kopbalk dat het venster met chat en @vermeldingen opent.
- **Stand in v1:** achter de flag `teambord` via `bordAan`: de server zet `teambord: true` in `/api/ik` (`server.mjs:667`) en de schil toont menu, teller en icoon alleen dan (`dzt-schil.js:684`, `dzt-schil.js:722`, `dzt-schil.js:728`, `dzt-schil.js:996`).
- **Wie:** wie het bord heeft (CHT-19), niet de agent (`server.mjs:667`).
- **Schermen:** het menu in groep Team met het item `/werk#chat` (`dzt-schil.js:684`); de teller bij dat item (`dzt-schil.js:917`); het chat-icoon in de kopbalk (`chatKnop`, `dzt-schil.js:985-1005`).
- **Routes, functie of taak:** `telChat` roept `GET /api/chat` aan en telt `ongelezen` over alle gesprekken (`dzt-schil.js:719-726`).
- **Regels:**
  - De teller ververst elke 60e3 ms zolang het venster zichtbaar is; daarnaast 1500 ms na het openen van een `#chat`-hash (`dzt-schil.js:722`, `dzt-schil.js:728-729`).
  - Het icoon opent het venster van `inbox.js` met alleen chat en @genoemd als dat op de pagina staat (`window.dztGesprekken`); anders is het een link naar `/werk#chat` (`dzt-schil.js:987-990`, `dzt-schil.js:998`).
  - De teller op het icoon is `window.dztGesprekTeller`, die `inbox.js` zet; boven 99 staat "99+" (`dzt-schil.js:1001`).
  - Zonder het bord geen menu-item, geen teller en geen icoon; de chat zelf blijft bereikbaar via `/werk#chat` (CHT-17).
- **Gegevens:** geen eigen; leest via `GET /api/chat`.
- **Toets:** geen toets gevonden voor de schil.
- **Zekerheid:** `[gecontroleerd]`; het venster zelf in `inbox/inbox.js` is niet helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Menu-item, `telChat`, `chatKnop` | `dzt-schil.js:684`, `dzt-schil.js:721`, `dzt-schil.js:993` |
| `teambord` in `/api/ik` | `server.mjs:667` |
