# BDR-07 Leveranciers en adviseurs uit het archief

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de pagina's onder de Vendors-database in het archief worden een lijst van leveranciers en partners met status en categorie. Daarnaast komen twee adviseurs in het overzicht: de boekhouding uit een eigen archiefpagina en het fiscaal advies uit een vaste leverancier.
- **Stand in v1:** aan (`bedrijf/bedrijf.mjs:49-53`).
- **Wie:** de import (BDR-04); lezen alleen de eigenaar.
- **Schermen:** het scherm Bedrijf in Sales, rubrieken Adviseurs en Leveranciers en partners.
- **Routes, functie of taak:** `uitArchief` (`bedrijf/bedrijf.mjs:49-53`) met de hulpen `keuze` en `keuzes` voor de Notion-velden (`bedrijf/bedrijf.mjs:22-23`).
- **Regels:**
  - Leveranciers: alleen pagina's met een titel die niet `DELETED` is, gesorteerd op titel volgens het Nederlands (`bedrijf/bedrijf.mjs:50`).
  - Per leverancier: label is de titel, waarde is de status en de categorieën met ` · ` ertussen, of `—` als beide leeg zijn; notitie is de website (`bedrijf/bedrijf.mjs:53`).
  - De margekolom van Vendors wordt bewust niet overgenomen (`bedrijf/bedrijf.mjs:27`).
  - Boekhouding: de pagina staat vast in `BRON` (`bedrijf/bedrijf.mjs:15`, namen niet overgenomen). Waarde is de titel zonder het deel tussen haakjes aan het eind; notitie is het domein na een `@` in de titel (`bedrijf/bedrijf.mjs:49`).
  - Fiscaal advies: de eerste leverancier waarvan de titel begint met een vaste naam (`bedrijf/bedrijf.mjs:51-52`, naam niet overgenomen). Die leverancier staat dan ook in de leverancierslijst.
- **Gegevens:** leest `notion_archief` (via BDR-04: `ouder_id` gelijk aan de Vendors-database, `bedrijf/bedrijf.mjs:62`); schrijft `bedrijf_gegeven` (rubrieken `leverancier` en `adviseur`).
- **Toets:** `bedrijf/toets.mjs:28-31` (boekhouding, fiscaal advies, volgorde zonder `DELETED`); `bedrijf/toets.mjs:33` (geen marge).
- **Zekerheid:** `[gecontroleerd]`. Hoeveel leveranciers in productie in het overzicht staan, is `[onbekend]`; zie [verschillen](../verschillen-documentatie-en-code.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| leveranciers | `bedrijf/bedrijf.mjs:50`, `bedrijf/bedrijf.mjs:53` |
| boekhouding | `bedrijf/bedrijf.mjs:49` |
| fiscaal advies | `bedrijf/bedrijf.mjs:51-52` |
| `keuze`, `keuzes` | `bedrijf/bedrijf.mjs:22-23` |
