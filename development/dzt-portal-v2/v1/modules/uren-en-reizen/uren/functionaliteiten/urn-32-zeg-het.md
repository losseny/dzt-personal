# URN-32 Zeg het

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker typt of spreekt één zin; een taalmodel zet die om in voorstellen (dag, waar, project, duur, wat, km). Er wordt niets geschreven tot hij per voorstel Ja tikt.
- **Stand in v1:** aan; geen flag in de code van de route (`urenapp/routes.mjs:284-305`). Zonder model geeft de route 503 en het model ontbreekt als de omgevingsvariabele `UREN_PG` gezet is (`urenapp/routes.mjs:287`, `server.mjs:949`). `[gecontroleerd]`.
- **Wie:** `uur.eigen`, niet het agent-account (`urenapp/routes.mjs:285`).
- **Schermen:** Uren-app, knop Zeg het op de held-kaart (`zegVenster`, `urenapp/urenapp.js:1280-1307`; microfoon via de spraakherkenning van de browser, `urenapp/urenapp.js:1255-1270`).
- **Routes, functie of taak:** `POST /api/urenzeg` (`urenapp/routes.mjs:284-305`).
- **Regels:** de tekst is 3 tot 600 tekens (`urenapp/routes.mjs:286`). Zonder model 503 (`urenapp/routes.mjs:287`); het model is ingesteld als `haiku` met een wachttijd van 90 seconden en is er niet als `UREN_PG` gezet is (`server.mjs:949`). Hooguit 30 vragen per persoon per dag, geteld in het geheugen van het proces (`urenapp/routes.mjs:289-291`). Het model krijgt de zin, de dag van vandaag en de lijst actieve projecten met klantnaam, hooguit 300 (`urenapp/zeg.mjs:13-21`, `urenapp/routes.mjs:292-293`). De keuring (`keurZeg`, `urenapp/zeg.mjs:27-40`): hooguit 8 stukken, alleen een project uit de lijst, een dag van 14 dagen terug tot en met vandaag, een duur van 1 tot 960 minuten, km van 0 tot 2000; wat niet klopt valt weg. De taak is de laatst gebruikte op dat project of anders de eerste actieve (`urenapp/routes.mjs:300-303`). De client wacht tot 100 seconden (`urenapp/urenapp.js:1300`).
- **Gegevens:** leest `project`, `klant`, `project_taak`, `uur`.
- **Toets:** `urenapp/toets.mjs:349`.
- **Zekerheid:** `[gecontroleerd]`; `vraagClaudeCli` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/urenzeg'`, `zegPrompt`, `keurZeg`, `zegVenster`, `micVeld` | `urenapp/routes.mjs:284`, `urenapp/zeg.mjs:13`, `urenapp/zeg.mjs:27`, `urenapp/urenapp.js:1280`, `urenapp/urenapp.js:1255` |
