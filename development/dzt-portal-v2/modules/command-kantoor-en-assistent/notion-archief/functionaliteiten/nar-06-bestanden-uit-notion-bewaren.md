# NAR-06 Bestanden uit Notion bewaren

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bestanden die in Notion zelf staan (in een blok, in een veld van het type files of als omslag) worden gedownload en als bytes
  in de database bewaard. Van een extern bestand wordt alleen de link bewaard.
- **Stand in v1:** aan; geen flag.
- **Wie:** zie NAR-01.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `bestandenUit` (`notion-archief/archiveer.mjs:52-63`), `haalBestand` (`notion-archief/archiveer.mjs:85-92`),
  de lus op `notion-archief/archiveer.mjs:133-143`; bij een verse lezing `GET /v1/pages/<id>` bij Notion (`notion-archief/archiveer.mjs:136`).
- **Regels:**
  - Blokken van het type `image`, `file`, `pdf`, `video` en `audio` op elke diepte; velden van het type `files` (elk bestand met zijn
    volgnummer); de omslag (`notion-archief/archiveer.mjs:58-61`).
  - De plek heet `blok:<id>`, `veld:<naam>:<volgnummer>` of `omslag`; de naam wordt op 300 tekens gekapt
    (`notion-archief/archiveer.mjs:56-61`).
  - Een bestand is intern als het een `file`-link heeft, anders extern (`notion-archief/archiveer.mjs:55-56`). Intern: downloaden. Extern:
    alleen `link` (`notion-archief/archiveer.mjs:138`).
  - Een plek die al bytes of een link heeft, wordt overgeslagen; een plek met alleen een fout wordt opnieuw geprobeerd
    (`notion-archief/archiveer.mjs:133`, `notion-archief/archiveer.mjs:135`).
  - Staat er een intern bestand in een veld of als omslag klaar, dan leest de ronde de pagina eerst vers (`GET /v1/pages/<id>`), omdat
    die links uit de zoeklijst komen en na een uur verlopen (`notion-archief/archiveer.mjs:134-136`). De links in blokken komen uit
    `leesBoom` van dezelfde pagina en worden niet ververst (`notion-archief/archiveer.mjs:136`).
  - Downloaden: wachttijd 300 seconden, omleidingen volgen (`notion-archief/archiveer.mjs:86`). Geen 2xx geeft fout `http_<status>`
    (`notion-archief/archiveer.mjs:87`). Groter dan 100 MB (`BESTAND_MAX`) volgens de kop `content-length` of na het lezen geeft
    `te_groot` (`notion-archief/archiveer.mjs:16`, `notion-archief/archiveer.mjs:88-90`). Een uitzondering geeft als fout de naam van de
    fout, gekapt op 60 tekens (`notion-archief/archiveer.mjs:138`).
  - `mime` is het type uit `content-type` zonder parameters (`notion-archief/archiveer.mjs:91`); `grootte` is het aantal bytes
    (`notion-archief/archiveer.mjs:141`).
  - Schrijven met `ON CONFLICT (archief_id, waar) DO UPDATE` (`notion-archief/archiveer.mjs:139-141`). Tellingen `tel.bestanden` en
    `tel.bestandFout` (`notion-archief/archiveer.mjs:142`).
  - Bij een database worden geen bestanden gehaald (`notion-archief/archiveer.mjs:113-120`).
- **Gegevens:** leest en schrijft `notion_archief_bestand`.
- **Toets:** `notion-archief/toets.mjs:52` (`bestandenUit` op een veld), `notion-archief/toets.mjs:54-58` (verse lezing, extern als link,
  een 403), `notion-archief/toets.mjs:70-77` (alleen het mislukte bestand opnieuw), `notion-archief/toets.mjs:78-82` (een bestand dat er
  al is blijft; vers lezen alleen als er een veldbestand te halen is). De grens van 100 MB wordt niet getoetst.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bestandenUit` | `notion-archief/archiveer.mjs:52` |
| `haalBestand` | `notion-archief/archiveer.mjs:85` |
| Verse lezing | `notion-archief/archiveer.mjs:136` |
| `BESTAND_MAX` | `notion-archief/archiveer.mjs:16` |
