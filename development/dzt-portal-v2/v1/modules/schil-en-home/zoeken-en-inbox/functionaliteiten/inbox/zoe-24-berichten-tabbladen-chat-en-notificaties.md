# ZOE-24 Berichten: tabbladen Chat en Notificaties en filters per groep

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie de chat mag, heeft naast het belletje een chat-icoon. Het venster heet dan Berichten en heeft twee tabbladen, Chat en Notificaties, elk met een eigen teller. De notificaties zijn te filteren per groep.
- **Stand in v1:** aan voor wie het chat-icoon heeft. Het icoon wordt gezet door `dzt-schil.js`, dat `data-chaticoon` op de pagina zet (`dzt-schil.js:997`); wie het krijgt, beslist de module schil met de server. Zonder icoon blijft alles in het belletje (`inbox/inbox.js:56-60`).
- **Wie:** wie het chat-icoon heeft.
- **Schermen:** het venster van het belletje; het chat-icoon opent het venster op het tabblad Chat via `window.dztGesprekken` (`inbox/inbox.js:354`, `dzt-schil.js:998`).
- **Routes, functie of taak:** alleen weergave: `apart`, `isGesprek`, `groep` en `teken` (`inbox/inbox.js:59-68`, `inbox/inbox.js:250-295`). De gegevens komen uit `GET /api/inbox` ([ZOE-10](zoe-10-de-eigen-inbox-lezen.md)).
- **Regels:**
  - Een gesprek is een melding van de soort `chat` of `genoemd` (`inbox/inbox.js:59`).
  - Het tabblad Chat toont alleen gesprekken; het tabblad Notificaties toont de rest (`inbox/inbox.js:250`, `inbox/inbox.js:317`).
  - De teller van Chat is `gesprek` uit de route; die van Notificaties is `ongelezen` min `gesprek` (`inbox/inbox.js:254-255`).
  - De groepen zijn Tickets, Projecten, Sales en geld en Systeem (`inbox/inbox.js:64`). De soorten `beveiliging`, `feedback` en `licentie` horen bij Systeem; verder bepaalt de app de groep: `service` → Tickets, `projecten` en `onderweg` → Projecten, `sales` → Sales en geld, de rest → Systeem (`inbox/inbox.js:65-66`).
  - Op Notificaties staan de filters Alles, elke groep die regels heeft (met het aantal ongelezen) en E-mail als er mail is (`inbox/inbox.js:287-288`).
  - Zonder chat-icoon zijn de filters Alles, Melding, Chat (wie de chat mag) en E-mail (wie een eigen mailbox heeft) (`inbox/inbox.js:285`, `inbox/inbox.js:289`). De filterbalk staat er alleen bij meer dan twee keuzes (`inbox/inbox.js:291`).
  - Op het tabblad Chat staat onderaan "Alle gesprekken openen"; een lege lijst toont "Geen chat of @vermelding." (`inbox/inbox.js:341-344`).
  - Komt het chat-icoon erbij terwijl de pagina open is (het signaal `dzt-chaticoon`), dan wordt de teller opnieuw gezet en het venster opnieuw getekend (`inbox/inbox.js:357`).
- **Gegevens:** geen eigen opslag.
- **Toets:** geen toets gevonden voor de weergave; de route met `zonderGesprek` staat in `inbox/toets.mjs` (regels 141-150).
- **Zekerheid:** `[gecontroleerd]` voor dit bestand. Wie het chat-icoon krijgt, is niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `isGesprek`, `apart` | `inbox/inbox.js:59-60` |
| `GROEP`, `groep` | `inbox/inbox.js:64-66` |
| De tabbladen | `inbox/inbox.js:255-259` |
| De filters | `inbox/inbox.js:286-295` |
| `window.dztGesprekken` | `inbox/inbox.js:354` |
| Het chat-icoon | `dzt-schil.js:988-1001` |
