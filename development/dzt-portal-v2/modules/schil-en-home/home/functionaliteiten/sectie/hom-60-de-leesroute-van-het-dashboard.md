# HOM-60 Het dashboard per onderdeel: de leesroute en haar poort

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Eén leesroute geeft per sectie de tegels met getal, ondertitel, toon en soms een reeks van acht weken, plus de grafieken. De getallen komen uit bestaande routes met dezelfde gebruiker.
- **Stand in v1:** aan; geen flag in de code van de route (`sectie/sectie.mjs:39-59`). `[gecontroleerd]`.
- **Wie:** Elke ingelogde gebruiker behalve het agent-account; Sales en Communicatie alleen de eigenaar (`sectie/sectie.mjs:43-47`).
- **Schermen:** `/#sectie/<naam>` (HOM-59).
- **Routes, functie of taak:** `GET /api/sectie` (`sectie/sectie.mjs:41`); aangesloten in `server.mjs:1056-1057`; op het portaaladres toegelaten in `PORTAAL_PAD` (`server.mjs:267`).
- **Regels:** Zonder gebruiker, voor het agent-account, bij een naam buiten `SECTIES` en bij Sales of Communicatie voor een ander dan de eigenaar geeft de route 404 met `onbekend` (`sectie/sectie.mjs:43-47`). De eigenaar is wie `cc.eigenaar` heeft en het e-mailadres van de eigenaar (`sectie/sectie.mjs:46`). Elke bron wacht hooguit 8000 ms; een fout of te laat geeft `null` voor die tegel en nooit een fout voor de hele sectie (`sectie/sectie.mjs:15`, `sectie/sectie.mjs:50-56`). In het log staan alleen de bron en de foutcode; 403 en 404 worden niet gelogd (`sectie/sectie.mjs:53`). Een bron wordt gelezen via `intern` met dezelfde context en een eigen querystring, zodat de rechten van die route gelden (`sectie/sectie.mjs:57`, `server.mjs:1056`). De dag van vandaag is de dag in Amsterdam (`sectie/sectie.mjs:48`). Een tegel is `{ href, getal, sub, toon, reeks }` (`sectie/sectie.mjs:37`).
- **Gegevens:** Leest `werkitem` rechtstreeks (zie HOM-61); verder via andere routes. Schrijft niets.
- **Toets:** `sectie/toets.mjs:72` (404 voor ieder ander, ook de agent en een onbekende sectie); `sectie/toets.mjs:104` (een bron die faalt).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakSectieRoutes`, `'GET /api/sectie'` | `sectie/sectie.mjs:39`, `sectie/sectie.mjs:41` |
| `stil`, `lees`, `WACHT_MS` | `sectie/sectie.mjs:50`, `sectie/sectie.mjs:57`, `sectie/sectie.mjs:15` |
| `SECTIES`, `tegel` | `sectie/sectie.mjs:14`, `sectie/sectie.mjs:37` |
| De aansluiting | `server.mjs:1056` |
