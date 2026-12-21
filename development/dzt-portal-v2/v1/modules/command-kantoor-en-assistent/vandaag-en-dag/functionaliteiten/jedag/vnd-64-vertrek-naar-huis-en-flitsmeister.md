# VND-64 Vertrek, naar huis, Flitsmeister en hoe vaak verversen

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de regels in de browser voor het moment van vertrek en de weg terug: wanneer afronden onderweg wordt, de regel "Naar huis", wanneer de app de rijtijd naar huis vraagt, wanneer Flitsmeister opent en hoe vaak de rit, de afstand en naar huis ververst worden. De route voor naar huis staat in [VND-41](../dag-logistiek/vnd-41-naar-huis.md); het startscherm dat dit gebruikt in [CMD-37](../../../command/functionaliteiten/startscherm/cmd-37-afronden-en-vertrekken.md), [CMD-40](../../../command/functionaliteiten/startscherm/cmd-40-naar-huis.md), [CMD-41](../../../command/functionaliteiten/startscherm/cmd-41-flitsmeister-bij-vertrek.md) en [CMD-39](../../../command/functionaliteiten/startscherm/cmd-39-volg-mijn-rit.md).
- **Stand in v1:** aan; Flitsmeister alleen op Android (`jedag.js:775-786`). `[gecontroleerd]`
- **Wie:** wie het startscherm opent.
- **Schermen:** het startscherm en de autostand (`app.js:7034`, `app.js:7040`, `app.js:7185-7187`, `app.js:7590`, `app.js:7597`, `app.js:7626`).
- **Routes, functie of taak:** `naAfronden` (`jedag.js:237-239`), `naarHuisTekst` (`jedag.js:240-244`), `naarHuisNodig` (`jedag.js:245-255`), `FLITS` en `flitsmeister` (`jedag.js:775-786`), `verversMs` en `verversNu` (`jedag.js:787-792`); geen eigen route.
- **Regels:**
  - Afronden wordt onderweg (met "Je bent vertrokken.") na Ik vertrek, als de positie "weg" zegt of als hij in de auto zit; alleen met een doel; zonder signaal blijft het afronden (`jedag.js:237-239`).
  - De regel "Naar huis: N min · M min file · thuis ~HH:MM"; file vanaf 3 minuten, anders "rustig op de weg"; zonder minuten of aankomst geen regel. Het antwoord van de server bevat nooit een adres (`jedag.js:240-244`).
  - Naar huis rekenen bij afronden of onderweg met doel naar huis; bij afsluiten met `{ avond: true }`; in de auto zonder zakelijke afspraak als doel, tenzij de eenvoudige autostand nog een afspraak met plek heeft. Anders niet (`jedag.js:245-255`).
  - Flitsmeister opent meteen alleen op een tik op Ik vertrek (een gebaar), op Android en met de instelling aan. Zag de locatie "weg" zonder tik, dan komt de grote knop Start Flitsmeister, omdat een browser zonder gebaar geen andere app mag openen; anders de kleine knop (`jedag.js:775-786`).
  - `FLITS` is een intent voor het pakket `nl.flitsmeister` met de Play Store als terugval (`jedag.js:782`).
  - Verversen: de live rit elke minuut zolang de autostand er is, anders elke twee minuten; de afstand elke minuut; naar huis elke minuut alleen in de autostand op de terugweg, anders elke vijf minuten; 5 seconden speling naast de peiling van 60 seconden (`jedag.js:787-792`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:1481-1504` (naar huis), `vandaag/toets-moment.mjs:637-692` (afronden en `naAfronden`), `vandaag/toets-moment.mjs:693-706` (Flitsmeister en verversen).
- **Zekerheid:** `[gecontroleerd]`; `jedag.js` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `naAfronden`, `naarHuisTekst`, `naarHuisNodig` | `jedag.js:239-255` |
| `FLITS`, `flitsmeister`, `verversMs`, `verversNu` | `jedag.js:782-792` |
