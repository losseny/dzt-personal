# NAR-07 Overslaan wat niet veranderde en alles opnieuw lezen

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een tweede ronde leest alleen wat sinds de vorige keer veranderde of de vorige keer misging. Met `--alles` wordt alles
  opnieuw gelezen.
- **Stand in v1:** aan; geen flag.
- **Wie:** zie NAR-01.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de kaart `bekend` en de voorwaarde in `archiveer` (`notion-archief/archiveer.mjs:103-111`).
- **Regels:**
  - Aan het begin leest de ronde van elke rij `id`, `bewerkt`, `fout` en of er een bestand met een fout bij hoort
    (`notion-archief/archiveer.mjs:104-105`).
  - Overgeslagen wordt een item als `alles` uit staat, de rij bestaat, `fout` leeg is, er geen bestand met een fout is en `bewerkt`
    gelijk is aan `last_edited_time` uit de zoeklijst (`notion-archief/archiveer.mjs:111`). Telt mee in `tel.overgeslagen`.
  - Dit geldt voor pagina's en databases gelijk (`notion-archief/archiveer.mjs:111`, vóór de splitsing op `notion-archief/archiveer.mjs:113`).
  - Een overgeslagen pagina krijgt geen nieuwe `gelezen_op` (`notion-archief/archiveer.mjs:111`).
  - Een pagina waarvan de tekst of de opmerkingen niet te lezen waren (`tel.onvolledig`) heeft geen `fout` en wordt de volgende ronde
    overgeslagen zolang hij in Notion niet verandert (`notion-archief/archiveer.mjs:123`, `notion-archief/archiveer.mjs:125`,
    `notion-archief/archiveer.mjs:111`). Zie [knelpunten](../knelpunten.md).
  - `--alles` zet `alles` aan (`notion-archief/archiveer.mjs:160`). Ook dan worden bestanden die er al zijn niet opnieuw gehaald
    (`notion-archief/archiveer.mjs:133`, `notion-archief/archiveer.mjs:135`).
- **Gegevens:** leest `notion_archief` en `notion_archief_bestand`.
- **Toets:** `notion-archief/toets.mjs:70-74` (twee overgeslagen, de pagina met een fout en die met een mislukt bestand opnieuw),
  `notion-archief/toets.mjs:78-81` (veranderd in Notion: alles opnieuw gelezen). `--alles` wordt niet getoetst.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bekend` | `notion-archief/archiveer.mjs:104` |
| Voorwaarde overslaan | `notion-archief/archiveer.mjs:111` |
