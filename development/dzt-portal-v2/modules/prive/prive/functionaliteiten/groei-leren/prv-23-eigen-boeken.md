# PRV-23 Leren: eigen boeken toevoegen en weghalen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een boek (titel en auteur) op de lijst van een pijler zetten, eventueel met de eigen PDF of EPUB. Uit het bestand haalt de
  server de hoofdstukken; de batch kan daarna per hoofdstuk een stuk maken (PRV-27). Een boek is ook weer weg te halen.
- **Stand in v1:** achter de flags `cc.groei` en `groei.leren` (beide false).
- **Wie:** de eigenaar; ook `npm run groei -- boeken-import` (`scripts/groei.mjs:6-7`, PRV-02).
- **Schermen:** Learning, de CEO-route (`learning.js:950`, module Learning).
- **Routes, functie of taak:** `POST /api/leren` met `{ boek }` (`groei/leren.mjs:662-678`) of `{ boekWeg }` (`groei/leren.mjs:679-684`);
  `voegBoekToe` (`groei/leren.mjs:502-509`); `leesBoek` (`groei/leren.mjs:483-500`) start `groei/boek_lees.py`.
- **Regels:**
  - Alleen de velden `sleutel`, `titel`, `auteur`, `pijler`, `bestand` (`groei/leren.mjs:663-664`); `sleutel` een uuid; dezelfde sleutel
    twee keer = één boek (`groei/leren.mjs:665`, `groei/leren.mjs:505`).
  - Titel en auteur 1 tot 200 tekens; een bekende pijler (`groei/leren.mjs:666-667`).
  - Bestand: `pdf` of `epub` in base64, hooguit 6 MB, met een controle op de eerste bytes (`groei/leren.mjs:669-674`).
  - Het lezen draait Python met PyMuPDF, met een klok van 60 seconden; geen tekst uit het boek in een log; niet te lezen = 422
    (`groei/leren.mjs:483-500`, `groei/boek_lees.py:1-15`).
  - Hoofdstukken uit de inhoudsopgave, anders uit koppen, anders per 15 pagina's; hooguit 60000 tekens per deel (`groei/boek_lees.py:6-12`);
    hooguit 200 hoofdstukken bewaard (`groei/leren.mjs:505`).
  - Het pad naar Python staat hard in de code met een gebruikersnaam, te vervangen door `UREN_PYTHON` (`groei/leren.mjs:34`, namen niet
    overgenomen).
  - Het bestand blijft privé in `personal_groei` (`groei/leren.mjs:499-500`).
- **Gegevens:** schrijft en verwijdert `personal_groei.leer_boek`.
- **Toets:** `groei/toets.mjs:399`, `groei/toets.mjs:413`.
- **Zekerheid:** `[gecontroleerd]`; `groei/boek_lees.py` is alleen op de kop gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'boek'`, `case 'boekWeg'` | `groei/leren.mjs:662`, `679` |
| `leesBoek`, `voegBoekToe` | `groei/leren.mjs:483`, `502` |
| `boek_lees.py` | `groei/boek_lees.py:1` |
