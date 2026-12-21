# VSL-22 Uitschrijven met Whisper op de server

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een idee-opname wordt op de server uitgeschreven met Whisper (large-v3-turbo, int8) via `sherpa-onnx-node`, in een eigen proces met lage prioriteit. De opname gaat naar geen enkele dienst. Tegelijk schrijft het proces een 16-bit WAV voor Drive (`idee/spraak.mjs:1-5`).
- **Stand in v1:** aan, alleen als de drie modelbestanden er staan; zonder model wacht de ronde zonder poging (`idee/spraak.mjs:19`, `idee/routes.mjs:70`, `server.mjs:2291`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen.
- **Routes, functie of taak:** `schrijfUit` (`idee/spraak.mjs:23-38`) en `hoofd` (`idee/spraak.mjs:40-57`), aangeroepen door de ronde (`idee/routes.mjs:81`, `server.mjs:2291`); `pcmVan`, `mono`, `wavVan`, `knip`, `schoonStuk` (`idee/kern.mjs:59-116`).
- **Regels:**
  - Het model staat in `<DZT_STEMMEN of C:/dzt-stemmen>/sherpa-onnx-whisper-turbo` (`idee/spraak.mjs:17-18`).
  - Het kindproces draait onder normaal met twee draden op de CPU; na 30 minuten wordt het gestopt met code `idee_spraak_timeout` (`idee/spraak.mjs:20`, `idee/spraak.mjs:23-28`, `idee/spraak.mjs:48`).
  - Fouten zijn alleen codes: `idee_geen_model`, `idee_spraak_fout`, `idee_spraak_start`; van de foutuitvoer wordt alleen de staart bewaard en nooit gelogd (`idee/spraak.mjs:30-36`).
  - De opname wordt mono en geknipt in stukken van hooguit 28 s op het stilste moment na 20 s; een stuk zonder geluid boven 0,004 valt weg (`idee/kern.mjs:91-110`).
  - Taal `nl`, taak `transcribe` (`idee/spraak.mjs:48`).
  - Tekst van een stuk zonder bekende verzonnen zinnen op stilte of muziek (`VERZONNEN`); dan valt het stuk weg (`idee/kern.mjs:112-116`, `idee/spraak.mjs:53-54`).
  - Uitvoer: `{ tekst, seconden, stukken }` (`idee/spraak.mjs:56`).
- **Gegevens:** geen tabel; bestanden in `MAP` (de WAV als `<id>.wav.tmp` en het transcript als `<id>.json`, `idee/routes.mjs:75`, `idee/routes.mjs:81`).
- **Toets:** `idee/toets.mjs:58-68` (knippen), `idee/toets.mjs:69-86` (tekst); de ronde met nep-spraak (`idee/toets.mjs:156`).
- **Zekerheid:** `[gecontroleerd]` voor de code; het echte model draait niet in de toets `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schrijfUit`, `hoofd`, `modelAanwezig` | `idee/spraak.mjs:23`, `idee/spraak.mjs:40`, `idee/spraak.mjs:19` |
| `knip`, `schoonStuk`, `VERZONNEN` | `idee/kern.mjs:95`, `idee/kern.mjs:116`, `idee/kern.mjs:114` |
