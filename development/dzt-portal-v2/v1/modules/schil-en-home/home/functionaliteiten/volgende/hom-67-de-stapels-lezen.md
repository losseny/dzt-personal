# HOM-67 De stapels die op de eigenaar wachten lezen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een leesroute geeft de stapels die op de eigenaar wachten met hun aantal, in een vaste volgorde: concepten en Kantoor-voorstellen samen, orders met een signaal, posts in review (elk een eigen stapel) en open feedback van het team.
- **Stand in v1:** aan; geen flag in de code van de route (`volgende/volgende.mjs:25-51`). `[gecontroleerd]`.
- **Wie:** Alleen de eigenaar: niet het agent-account, met `cc.eigenaar` en het e-mailadres van de eigenaar; ieder ander krijgt 404 (`volgende/volgende.mjs:29`).
- **Schermen:** Geen eigen scherm; de knop Volgende in de schil gebruikt de route (HOM-68).
- **Routes, functie of taak:** `GET /api/volgende` (`volgende/volgende.mjs:27`); aangesloten in `server.mjs:1058-1059`; op het portaaladres toegelaten in de lijst voor de eigenaar (`server.mjs:284`).
- **Regels:** De bronnen: de teller van de mailmodule (`/api/v1/concepten?teller=1`), `GET /api/kantoor` (het veld `opJou`), `GET /api/orders` (orders met een signaal), `GET /api/marketing` (posts met één reviewstatus; in de waarde staat een naam, niet overgenomen, `volgende/volgende.mjs:47`) en `GET /api/feedback?alle=1` (meldingen met de stand `nieuw`, `gezien` of `opgepakt`) (`volgende/volgende.mjs:38-48`, `volgende/volgende.mjs:13`). Elke bron wacht hooguit 8000 ms; een bron die faalt of niet mag telt niet mee en geeft geen fout (`volgende/volgende.mjs:12`, `volgende/volgende.mjs:30-36`). In het log alleen de bron en een code; 403 en 404 worden niet gelogd (`volgende/volgende.mjs:33`). Alleen stapels met iets erin komen terug (`volgende/volgende.mjs:16-23`). Het antwoord is `{ n, stapels }` met `n` als som (`volgende/volgende.mjs:49`).
- **Gegevens:** Leest via andere routes; schrijft niets. De parameter `db` gaat mee naar de interne routes als `c` (`volgende/volgende.mjs:37`).
- **Toets:** `volgende/toets.mjs:7-9` (de zuivere functie `stapels`); de route zelf met haar poort: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakVolgendeRoutes`, `'GET /api/volgende'` | `volgende/volgende.mjs:25`, `volgende/volgende.mjs:27` |
| `stapels`, `FB_OPEN`, `WACHT_MS` | `volgende/volgende.mjs:16`, `volgende/volgende.mjs:13`, `volgende/volgende.mjs:12` |
| De aansluiting | `server.mjs:1058` |
