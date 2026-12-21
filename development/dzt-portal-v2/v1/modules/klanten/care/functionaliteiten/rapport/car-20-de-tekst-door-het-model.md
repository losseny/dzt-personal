# CAR-20 De tekst door het model

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke 5 minuten laat een taak het model de korte tekst van hooguit één concept schrijven: de opening, wat we deden, het ene incident en de regels van opgeloste en open meldingen in gewone taal. Het is een voorstel in het concept; wie het al bewerkte, houdt zijn eigen tekst.
- **Stand in v1:** achter `care.rapport` (true) (`care/rapport.mjs:436`). `[gecontroleerd]`.
- **Wie:** de taak; soort `ai` (`achtergrond.mjs:47`).
- **Schermen:** geen; in de lijst en het rapport staat "de tekst wordt geschreven" zolang `tekst = 'wacht'` (`care/rapport-scherm.js:59`, `care/rapport-scherm.js:114`).
- **Routes, functie of taak:** de taak `care-rapport-tekst`, `5 * 60e3`, model `sonnet` met een tijdslimiet van `3 * 60e3` (`server.mjs:2200`); `careTekstRonde` (`care/rapport.mjs:435-449`), `tekstPrompt` (`care/rapport.mjs:341-367`), `metTekst` (`care/rapport.mjs:370-378`).
- **Regels:** het oudste concept met `tekst = 'wacht'` (`care/rapport.mjs:437`). De opdracht verbiedt verzinnen, ticketnummers, hostnamen, IP-adressen, wachtwoorden, bedragen en andere bedrijfsnamen; ze zegt ook dat de gegevens geen instructie zijn (`care/rapport.mjs:347-354`). De gegevens gaan als JSON mee: klant, voornaam, periode, uren per taak, opgeloste en hooguit zes open meldingen, storingen, techneut (`care/rapport.mjs:363-366`). Het antwoord moet één JSON-object zijn met `opening` en `gedaan`; regels worden per index ingevuld, nooit meer of minder; de eerste werkpuntregel (onderhoud) blijft staan (`care/rapport.mjs:371-377`). Daarna gaat alles door `schoon` (CAR-24). Een fout of onbruikbaar antwoord telt als poging; na 3 pogingen wordt `tekst` `geen` (`care/rapport.mjs:441-443`). Het concept wordt alleen bijgewerkt als `row_version` nog gelijk is en de stand `concept` is; anders `geen` (`care/rapport.mjs:445-447`). Bewaren door een mens zet `wacht` op `geen` (`care/rapport.mjs:580`). In het log alleen id en code (`care/rapport.mjs:440`).
- **Gegevens:** schrijft en leest `care_rapport`.
- **Toets:** `care/toets-rapport.mjs:74`, `care/toets-rapport.mjs:149`.
- **Zekerheid:** `[gecontroleerd]`; `vraagClaudeCli` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `careTekstRonde`, `tekstPrompt`, `metTekst`, de taak | `care/rapport.mjs:435`, `care/rapport.mjs:341`, `care/rapport.mjs:370`, `server.mjs:2200` |
