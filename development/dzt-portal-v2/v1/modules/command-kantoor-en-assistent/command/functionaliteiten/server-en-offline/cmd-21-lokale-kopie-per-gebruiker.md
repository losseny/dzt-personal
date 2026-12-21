# CMD-21 Lokale kopie per gebruiker

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk geslaagd `GET`-antwoord gaat per gebruiker in een eigen IndexedDB op het toestel, met de tijd erbij. Notities hebben een
  volledige kopie die met `?sinds=` wordt bijgehouden.
- **Stand in v1:** aan op app.; op het portaal bewaart Command niets (`app.js:5135`).
- **Wie:** de ingelogde gebruiker.
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** `lokaal` (`app.js:5101-5128`), `bewaarLokaal` (`app.js:5134-5139`), `NIET_LOKAAL` (`app.js:5088` en de
  regels waar het gevuld wordt).
- **Regels:**
  - De database heet `dzt-uren-<id>` met de stores `cache`, `notities`, `wachtrij` en `mislukt` (`app.js:5105-5107`, `app.js:5113`).
  - Zonder gekozen gebruiker geen database (`app.js:5103-5104`); de laatste gebruiker staat in `localStorage` `dzt-laatste-ik`
    (`app.js:5113`, `app.js:5129`).
  - Nooit op het toestel: `/api/reis`, `/api/reisbijlage` (privé), `/api/urenvoorstel`, `/api/vraag`, `/api/feedback`,
    `/api/ritvergoeding?…`, `/api/kantoor?alleen=schrijft`, `/api/moment`, `/api/dag`, `/api/dagtitels`, `/api/routesteller`,
    `/api/open?vers…` (`app.js:5090-5093`, `app.js:5332`, `app.js:6519`, `app.js:6976-6977`, `app.js:7043`, `app.js:7646`).
  - `/api/notities` gaat niet als antwoord in de cache maar via de notitiekopie ([CMD-24](cmd-24-synchroniseren-en-niet-verwerkt.md),
    `app.js:5138`).
  - `ruim` haalt kopieën van voor een grens weg, behalve de meta-rijen, de wachtrij, wat mislukte en de notities (`app.js:5116-5118`).
  - `wis` haalt de hele database weg bij uitloggen (`app.js:5121-5126`).
- **Gegevens:** IndexedDB `dzt-uren-<id>`; `localStorage` `dzt-laatste-ik`.
- **Toets:** `toets.mjs:2655` toetst dat `NIET_LOKAAL` als lege lijst begint; de latere vulling is niet getoetst (zie
  [knelpunten](../../knelpunten.md)).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `NIET_LOKAAL` | `app.js:5088-5093` |
| `lokaal` | `app.js:5101-5129` |
| `bewaarLokaal` | `app.js:5134-5139` |
