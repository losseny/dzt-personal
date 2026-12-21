# NAR-01 Een archiefronde draaien op de opdrachtregel

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar start met `node notion-archief/archiveer.mjs [--alles]` één ronde die alles wat de Notion-sleutel ziet naar het
  archief schrijft. Onderweg en aan het eind schrijft het script tellingen naar de console.
- **Stand in v1:** aan; geen flag. Alleen met de hand: er is geen achtergrondtaak en geen route (`notion-archief/archiveer.mjs:12`,
  `notion-archief/archiveer.mjs:154`).
- **Wie:** wie het script kan starten met de databaserol `dzt_uren_eigenaar` en het geheim `notion-cc` (`notion-archief/archiveer.mjs:157`,
  `notion-archief/archiveer.mjs:160`).
- **Schermen:** geen scherm (opdrachtregel).
- **Routes, functie of taak:** het startblok `notion-archief/archiveer.mjs:154-167` roept `archiveer` aan (`notion-archief/archiveer.mjs:95`).
- **Regels:**
  - Het startblok draait alleen als het bestand zelf wordt gestart en `--toets` ontbreekt; bij een import door de toets draait het niet
    (`notion-archief/archiveer.mjs:154`).
  - De verbinding gaat als eigenaar (`openDb({ rol: 'eigenaar' })`, `notion-archief/archiveer.mjs:157`); de client krijgt de sleutel uit
    het geheim `notion-cc` (`notion-archief/archiveer.mjs:160`). Waarde niet overgenomen.
  - `--alles` zet `alles` aan: dan wordt niets overgeslagen (`notion-archief/archiveer.mjs:160`, zie NAR-07).
  - Elke 250 items logt de ronde de voortgang en de tellingen als JSON, met een tijdstempel (`notion-archief/archiveer.mjs:109`,
    `notion-archief/archiveer.mjs:160`).
  - Aan het eind: de tellingen van de ronde (`gezien`, `paginas`, `databases`, `overgeslagen`, `bestanden`, `bestandFout`, `fouten`,
    `onvolledig`) en de duur in minuten (`notion-archief/archiveer.mjs:106`, `notion-archief/archiveer.mjs:161`); daarna een overzicht uit
    de database: aantal pagina's, databases, rijen met fout, de grootte van de kolom `blokken`, het aantal bestanden met inhoud en de
    totale bestandsgrootte (`notion-archief/archiveer.mjs:162-165`).
  - In het log staan alleen aantallen en groottes, geen titels of inhoud (`notion-archief/archiveer.mjs:11`,
    `notion-archief/archiveer.mjs:109`, `notion-archief/archiveer.mjs:161-165`).
  - De verbinding gaat altijd dicht, ook bij een fout (`notion-archief/archiveer.mjs:166`). Een fout buiten de lus per item (bijvoorbeeld
    in de zoeklijst) breekt de ronde af; er is daarvoor geen eigen afvang `[gecontroleerd]` (`notion-archief/archiveer.mjs:98-102`).
- **Gegevens:** leest en schrijft `notion_archief` en `notion_archief_bestand`.
- **Toets:** `notion-archief/toets.mjs:56` roept `archiveer` direct aan; het startblok zelf wordt niet getoetst.
- **Zekerheid:** `[gecontroleerd]`. Hoe vaak en door wie de ronde in productie draait is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Startblok | `notion-archief/archiveer.mjs:154` |
| `archiveer` | `notion-archief/archiveer.mjs:95` |
| Tellingen `tel` | `notion-archief/archiveer.mjs:106` |
| Eindoverzicht uit de database | `notion-archief/archiveer.mjs:162` |
