# ACH-13 Het scherm AI en automatisering (Instellingen, Achtergrond)

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet per achtergrondtaak de soort, het interval, de stand, de laatste ronde, het laatste succes, de laatste fout en de modelaanroepen. Daaronder staan drie bronnen: de back-up, de Gmail-sync per mailbox en de hartslag van de triage.
- **Stand in v1:** aan.
- **Wie:** alleen de eigenaar: het recht `cc.eigenaar` en het e-mailadres van de eigenaar (`server.mjs:687`, `fit/routes.mjs:17`). Een ander krijgt 403 en de tekst "Alleen de eigenaar kan deze taken bekijken." (`app.js:3198`).
- **Schermen:** Command, Instellingen, tabblad `achtergrond` met de titel "AI en automatisering" (`app.js:3132`, `app.js:3193-3312`); pad `#instellingen/achtergrond`. Links erheen: de zoeklijst van Command (`app.js:571`), een kaart in het portaal (`portaal/portaal.js:1941`) en de signalen van de triggers (`regels/kern.mjs:38`, `regels/kern.mjs:50`).
- **Routes, functie of taak:** `GET /api/achtergrond` (`server.mjs:686-696`). Het deel `taken` is `achtergrond.lijst()` van ACH-05; de delen `backup`, `gmail` en `hartslag` komen uit andere modules.
- **Regels:**
  - De route geeft `taken`, `backup`, `gmail` en `hartslag`; `hartslag` alleen met de vlag `cc.triage` aan (`server.mjs:689-695`).
  - Zonder register geeft `taken` een lege lijst (`server.mjs:690`).
  - Het scherm sorteert: rood eerst, dan oranje, dan wat bezig is, dan de rest (`app.js:3221-3226`).
  - Vier cijfers bovenaan: AI-taken (soort `ai` en actief), Nu bezig, Aandacht nodig (rood, met het aantal oranje erbij) en Modelaanroepen van vandaag (`app.js:3232-3236`).
  - Zoeken op taaknaam en drie filters: Alleen AI, Rood of oranje, Nu bezig; een knop Wis filters (`app.js:3216`, `app.js:3257-3265`).
  - De tekst van de stand: "Vastgelopen sinds", "Geen recente uitvoering", "Mislukt", "Bezig sinds", "Model gepauzeerd" of de tekst bij de kleur (`app.js:3242-3249`, `app.js:3192`).
  - Een taak die niet meer is aangemeld krijgt "niet meer ingesteld" (`app.js:3283`).
  - De modelaanroepen tonen vandaag, de laatste 7 kalenderdagen en de tokens met het aantal gemeten aanroepen (`app.js:3207-3214`).
  - Het scherm leest alleen; er is geen knop die een taak start, stopt of wijzigt (`app.js:3193-3312`).
  - Bij 404 van de route toont het scherm "Komt na de volgende herstart van de server." (`app.js:3199`, `app.js:3202`).
- **Gegevens:** leest de stand in het geheugen; de andere delen lezen `mailboxes`, `gmail_connections`, `gmail_sync_state` en het bestand van de laatste back-up (`server.mjs:688-694`).
- **Toets:** geen toets gevonden op `GET /api/achtergrond` in de gelezen delen van `toets.mjs` `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/achtergrond'` | `server.mjs:686` |
| `achtergrondTab`, `OORDEEL` | `app.js:3193`, `app.js:3192` |
| Het tabblad in Instellingen | `app.js:3132` |
