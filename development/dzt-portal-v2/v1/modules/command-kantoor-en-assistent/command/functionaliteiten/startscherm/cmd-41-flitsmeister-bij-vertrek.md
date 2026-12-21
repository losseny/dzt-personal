# CMD-41 Flitsmeister bij vertrek

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op Android opent Ik vertrek de app Flitsmeister; ziet de locatie dat je weg bent, dan staat er een grote knop Start
  Flitsmeister in de autostand; verder een kleine knop Flitsmeister.
- **Stand in v1:** aan, alleen op Android (`app.js:7029`) en alleen als de instelling per toestel niet uit staat (`app.js:7030-7033`).
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de autostand (`app.js:7184-7187`); de instelling in Persoonlijk
  ([CMD-17](../instellingen/cmd-17-persoonlijk-weergave-onderweg-en-agenda.md)).
- **Routes, functie of taak:** `FLITS` en `flitsmeister` (`jedag.js:775-786`); `flitsNu`, `vertrekNu` (`app.js:7035-7042`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-64](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-64-vertrek-naar-huis-en-flitsmeister.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:** openen alleen op een tik (een gebaar), want zonder gebaar mag een browser geen andere app openen (`jedag.js:778-780`,
  `app.js:7040`); geen app geïnstalleerd: de Play Store (`jedag.js:782`).
- **Gegevens:** `localStorage` `dzt-flits`.
- **Toets:** `vandaag/toets.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `FLITS`, `flitsmeister` | `jedag.js:782-786` |
| `ANDROID`, `flits`, `flitsAan`, `flitsNu`, `vertrekNu` | `app.js:7028-7042` |
