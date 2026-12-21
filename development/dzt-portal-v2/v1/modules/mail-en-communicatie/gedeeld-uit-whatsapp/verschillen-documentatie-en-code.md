# Gedeeld uit WhatsApp: verschillen tussen documentatie en code

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `docs/deel-iphone.md:14` en `docs/deel-iphone.md:76`: binnen een halve minuut maakt Claude er een voorstel van | In de code staat geen termijn. De route wekt de ronde (`deel/routes.mjs:50`); het model krijgt `timeoutMs: 3 * 60e3` (`server.mjs:2308`); de vaste tik is `2 * 60e3` (`server.mjs:2307`) |
| `CLAUDE.md:1045-1047`: de routes van Gedeeld wekken hun ronde | Opnieuw wekt de ronde niet (`deel/routes.mjs:133-139`); alleen `POST /api/deel` en `POST /api/gedeeld` doen dat (`deel/routes.mjs:50`, `deel/routes.mjs:104`) |
| `docs/deel-iphone.md:17`: je ziet het in Service onder Gedeeld uit WhatsApp | Er is geen knop in het menu van Werk (`werk/scherm.js:4949`); het scherm opent via het kaartje, na delen vanaf Android of met `#gedeeld` (`werk/scherm.js:932`, `werk/scherm.js:4981`, `werk/scherm.js:4995`) |
| `docs/deel-iphone.md:18` en het commentaar `werk/scherm.js:924`: voor de rest van het team bestaat dit scherm niet | De route bestaat niet voor anderen (`deel/routes.mjs:81`); de app opent de pagina wel voor wie `werk.gebruiken` heeft en toont dan "Dit bestaat niet (meer), of het is niet voor jou." (`werk/scherm.js:4995`, `werk/scherm.js:5022-5023`) |
| `docs/deel-iphone.md:84`: `{"fout":"onbekend"}` of "niet aangemeld" als de sleutel niet klopt | De route valt door naar de gewone stroom; het antwoord is wat een route die niet bestaat krijgt (`deel/routes.mjs:28`, `server.mjs:1461`, `deel/toets.mjs:77-82`). Welk antwoord dat precies is per host, is niet nagegaan `[onbekend]` |
| Commentaar `server.mjs:1460` en `deel/routes.mjs:39`: JSON of platte tekst | Ook een formulier (`application/x-www-form-urlencoded`) met het veld `tekst` wordt aangenomen (`deel/kern.mjs:19-21`, `deel/toets.mjs:22`) |
| Commentaar `deel/kern.mjs:2`: de eigenaar deelt vanaf zijn iPhone | Sinds 11 november 2026 ook vanaf Android via de Werk-app (`deel/routes.mjs:10-11`, `deel/routes.mjs:96-106`) |
| `docs/deel-iphone.md:19-20`: er wordt nooit iets verstuurd | In de gelezen code (`deel/`, `maakTicket`) is geen bericht naar buiten gevonden (`werk/routes.mjs:94-109`). Of een ticket met toewijzing elders een melding geeft, is niet nagegaan `[onbekend]` |

Niet als verschil gevonden: de grenzen in de handleiding (10000 tekens, 60 per uur, tien minuten voor Opnieuw) komen overeen met de code (`docs/deel-iphone.md:79-83`, `docs/deel-iphone.md:89-90`; `deel/kern.mjs:8`, `deel/routes.mjs:22`, `deel/routes.mjs:83`).
