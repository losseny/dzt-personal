# VSL-24 De idee-ronde naar Google Drive

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke twee minuten pakt de ronde de oudste wachtende opname: uitschrijven (VSL-22), uitwerken (VSL-23) en dan in Drive in de map Ingesproken de opname als WAV en de notitie als Google Doc. Pas als beide er staan, gaan de bestanden van schijf.
- **Stand in v1:** aan; geen flag. Zonder model op schijf geeft de ronde `geen_model`, zonder Drive-toegang `geen_drive`; beide tellen niet als poging (`idee/routes.mjs:70-72`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen; de stand staat in Achtergrond (`idee/routes.mjs:62-63`) en in `npm run idee -- stand` (VSL-25).
- **Routes, functie of taak:** achtergrondtaak `idee`, elke `2 * 60e3` ms, soort ai (`server.mjs:2291-2292`, `achtergrond.mjs:40`); `ideeRonde` (`idee/routes.mjs:66-105`); Drive via `drive.toegang`, `drive.zorgVoorMap`, `drive.upload` (`idee/routes.mjs:71`, `idee/routes.mjs:87`, `idee/routes.mjs:91`, `idee/routes.mjs:95`).
- **Regels:**
  - Eén opname per ronde, status `wacht` en de wachttijd voorbij, de oudste eerst (`idee/routes.mjs:67-69`).
  - De poging wordt vooraf opgehoogd; de derde is de laatste (`MAX_POGINGEN`, `idee/routes.mjs:24`, `idee/routes.mjs:73-74`).
  - Het transcript blijft als JSON naast de opname staan, zodat een nieuwe poging niet opnieuw uitschrijft; een kapot tussenbestand telt als niet uitgeschreven (`idee/routes.mjs:77-81`).
  - Faalt het model of is het antwoord onbruikbaar, dan opnieuw; bij de laatste poging gaat het door zonder uitwerking (`idee/routes.mjs:83-86`).
  - De WAV gaat één keer naar Drive: het Drive-id gaat meteen in `audio_id` en een volgende poging slaat de upload over (`idee/routes.mjs:89-93`).
  - De Doc gaat als HTML met het mimetype van een Google Doc (`idee/routes.mjs:95`).
  - Klaar: status `klaar`, `doc_id`, `klaar_op`; de opname, de WAV en het transcript gaan van schijf (`idee/routes.mjs:96-97`). Uitkomst `uitgewerkt` of `alleen_tekst` (`idee/routes.mjs:98`).
  - Een fout: code (hooguit 40 tekens) in `fout`, wachten `10 * poging` minuten; bij de laatste poging status `mislukt`; de fout gaat door naar Achtergrond (`idee/routes.mjs:99-103`). Een mislukte opname blijft op schijf (`idee/routes.mjs:9-10`).
  - De map in Drive heet `Ingesproken` (`idee/routes.mjs:23`).
- **Gegevens:** leest en schrijft `idee_opname`; bestanden in `MAP`; Google Drive.
- **Toets:** `idee/toets.mjs:156-218` (de ronde, herkansing, nooit twee keer dezelfde opname in Drive, drie keer Drive kapot), `idee/toets.mjs:219` (nooit tekst in de database).
- **Zekerheid:** `[gecontroleerd]`. Wat `drive.mjs` doet (rechten, de plek van de map) is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ideeRonde`, `MAX_POGINGEN`, `DRIVE_MAP`, `MAP` | `idee/routes.mjs:66`, `idee/routes.mjs:24`, `idee/routes.mjs:23`, `idee/routes.mjs:22` |
| Taak `idee` | `server.mjs:2290-2292` |
