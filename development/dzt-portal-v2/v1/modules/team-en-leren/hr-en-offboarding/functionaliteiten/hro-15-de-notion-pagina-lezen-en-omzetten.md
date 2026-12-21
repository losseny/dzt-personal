# HRO-15 De Notion-pagina lezen en omzetten

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server leest de blokken van één vaste Notion-pagina en maakt er een model van: de laatste werkdag, statusregels, weken met taken, een producttabel en een logboek.
- **Stand in v1:** aan.
- **Wie:** het systeem, bij een lezing (HRO-17, HRO-18).
- **Schermen:** geen scherm; de uitkomst staat in HRO-14.
- **Routes, functie of taak:** `leesBlokken` (`offboarding/routes.mjs:26-39`), `leesPagina` (`offboarding/kern.mjs:115-147`), `periode` (`offboarding/kern.mjs:69-87`), `logRegel` (`offboarding/kern.mjs:90-98`), `producten` (`offboarding/kern.mjs:100-107`).
- **Regels:**
  - De pagina is vast (`PAGINA`, `offboarding/kern.mjs:15`).
  - Blokken per 100, met kinderen tot drie lagen diep (een tabel altijd); geen subpagina, database of gesynchroniseerd blok; meer dan 20 pagina's met blokken geeft `te_lang` (`offboarding/routes.mjs:19`, `offboarding/routes.mjs:30-36`).
  - De laatste werkdag en een naam komen uit een quote, callout of alinea met "laatste werkdag"; anders 30 november 2026 (`offboarding/kern.mjs:19`, `offboarding/kern.mjs:116-118`). De naam gaat alleen in de titel van het antwoord (`offboarding/kern.mjs:129`, `offboarding/kern.mjs:181`).
  - Een sectie begint bij een kop 1 of 2; een kop 3 hoort bij de sectie erboven (`offboarding/kern.mjs:119-124`). De sectie wordt herkend aan het begin van de kop: Status, Producten, Logboek, Bronnen; een teken of emoji vooraan telt niet (`offboarding/kern.mjs:48`, `offboarding/kern.mjs:130-135`).
  - Elke andere sectie met vinkjes is een week; ingesprongen vinkjes tellen mee; een sectie zonder vinkjes telt niet (`offboarding/kern.mjs:126-128`, `offboarding/kern.mjs:136-138`).
  - De periode van een week uit de kop: een weeknummer (ISO, maandag tot en met zondag), een reeks als "2 t/m 6 nov", een open begin "t/m 1 nov" of een losse datum (`offboarding/kern.mjs:69-87`); alleen echte maandnamen (`offboarding/kern.mjs:52-53`). Een week zonder periode is de fout `periode_onbekend` (`offboarding/kern.mjs:139-141`).
  - De producttabel heeft zeven kolommen, herkend aan het begin van de kop; ontbreekt er een, dan `kolommen_onbekend` (`offboarding/kern.mjs:22-23`, `offboarding/kern.mjs:103-105`). Twee kolomnamen bevatten een naam (namen niet overgenomen).
  - Een logregel heeft een datum vooraan in een van drie vormen, of geen datum (`offboarding/kern.mjs:89-98`).
  - Geen weken of geen producten: `pagina_onbekend` (`offboarding/kern.mjs:145`).
- **Gegevens:** geen; het model wordt in `instelling` bewaard (HRO-17).
- **Toets:** `offboarding/toets.mjs:15-92` (de parser op de vaste pagina `offboarding/fixture-pagina.json`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesBlokken`, `leesPagina`, `periode`, `logRegel`, `producten`, `KOLOMMEN` | `offboarding/routes.mjs:26`, `offboarding/kern.mjs:115`, `offboarding/kern.mjs:69`, `offboarding/kern.mjs:90`, `offboarding/kern.mjs:100`, `offboarding/kern.mjs:22` |
