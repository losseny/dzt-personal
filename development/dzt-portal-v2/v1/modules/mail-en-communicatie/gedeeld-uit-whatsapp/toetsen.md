# Gedeeld uit WhatsApp: toetsen

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `deel/toets.mjs` | ja (`package.json:18`; los: `npm run toets:deel`, `package.json:150`) | De kern: `tekstUit` (JSON, formulier, platte tekst, NUL, grenzen), de prompt tegen drie aanhalingstekens, `keurVoorstel` (`deel/toets.mjs:11-30`). De rechten van de runtime op de tabellen (`deel/toets.mjs:51-52`). Het script: nieuw, intrekken, fouten (`deel/toets.mjs:58-67`). De route vóór de identiteit: zonder geldige sleutel hetzelfde antwoord als een route die niet bestaat, ook met sleutels van de idee-recorder en het seintje; JSON en platte tekst; dubbele opdracht; de rem (`deel/toets.mjs:69-99`). Alleen de eigenaar (`deel/toets.mjs:101-116`). De ronde met een nepmodel: alleen actieve klanten, klant buiten de lijst, geen JSON, Opnieuw, Weg tijdens het voorstellen, herstart, niet zakelijk (`deel/toets.mjs:119-151`). Maak ticket: schakelaars uit geeft 409, fouten in de invoer, het ticket, tweede tik, ticket gaat niet weg, afgehandeld (`deel/toets.mjs:153-171`). Geen tekst in audit en stand (`deel/toets.mjs:173-180`). Delen vanaf Android, ook op het portaal (`deel/toets.mjs:182-198`) |
| `werk/toets-offline.mjs` | ja (`package.json:18`) | `soortVan` geeft `gedeeld` voor `POST /api/gedeeld`; Maak ticket wacht niet; de lijst wordt niet bewaard; bij delen eerst de route, dan `#gedeeld` in het adres; `share_target` in het manifest (`werk/toets-offline.mjs:18`, `werk/toets-offline.mjs:20`, `werk/toets-offline.mjs:28`, `werk/toets-offline.mjs:134`, `werk/toets-offline.mjs:150`, `werk/toets-offline.mjs:196-197`) |
| `werk/toets.mjs` | ja (`package.json:18`) | Het manifest per adres met `share_target.action` (`werk/toets.mjs:976-980`) |
| `achtergrond.mjs --toets` | ja (`package.json:18`) | Elke taak heeft een soort in `SOORT`, dus ook `deel` (`achtergrond.mjs:493`) |

In de toets begint de schakelaar `werk` en `werk.schrijver` uit en zet de toets ze aan om een ticket te maken (`deel/toets.mjs:155-156`).

## Wat de toetsen niet dekken, voor zover te zien

- Het scherm `#gedeeld` (velden, peiling, knoppen) en het kaartje bij Mijn werk: geen toets gevonden buiten de volgorde in `werk/toets-offline.mjs:134`.
- Dat Opnieuw de ronde niet wekt.
- De taak `deel` in `server.mjs` met de echte aanroep van het model (de toets gebruikt een nepmodel, `deel/toets.mjs:121-122`).
- De bereikbaarheid van `POST /api/deel` per host.
- De herkomstcontrole (`Origin`) en de grens van `64 * 1024` bytes: niet gezien in de kopregels van de blokken `[onbekend]`.
