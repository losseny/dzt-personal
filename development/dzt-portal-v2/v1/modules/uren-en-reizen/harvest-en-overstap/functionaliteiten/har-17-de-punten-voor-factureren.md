# HAR-17 De punten voor factureren

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de zes blokkerende punten van de overstapcheck: zonder deze gaat factureren mis volgens het commentaar (`overstap.mjs:2-3`).
- **Stand in v1:** aan, als deel van `GET /api/overstap` (HAR-16).
- **Wie:** zoals HAR-16.
- **Schermen:** het blok Overstap (HAR-19).
- **Routes, functie of taak:** `GET /api/overstap` (`overstap.mjs:12`), deel: de punten `bedrijf`, `klant_adres`, `klant_btw`, `tarief`, `care`, `nummering`.
- **Regels:**
  - `bedrijf`: in de instelling `bedrijf` moeten naam, adres, KvK, btw-id en IBAN gevuld zijn; de uitleg noemt wat ontbreekt (`overstap.mjs:8`, `overstap.mjs:19-21`).
  - `klant_adres`: actieve klanten met een factureerbaar project en factureerbare uren vanaf 1 januari 2026 hebben een factuuradres of anders een adres (`overstap.mjs:24-29`). Met `bewerk` per klant (`overstap.mjs:29`).
  - `klant_btw`: van die klanten heeft elke klant met `btw_behandeling` `verlegd_eu` een btw-nummer (`overstap.mjs:30-31`). Met `bewerk` per klant.
  - `tarief`: actieve, factureerbare projecten op `nacalculatie` of `care` met factureerbare uren in de laatste 120 dagen hebben een verkooptarief; de lijst staat op aantal regels aflopend (`overstap.mjs:34-40`). Met `bewerk` per project.
  - `care`: elk actief project op `care` heeft een rij in `care_contract` (`overstap.mjs:42-45`). Zonder `bewerk`.
  - `nummering`: er staat ten minste één numeriek nummer van hooguit negen cijfers in `harvest_factuur`; de uitleg noemt het laatste nummer uit het portaal en het hoogste uit Harvest, of het eerste nummer dat het portaal zal geven (`overstap.mjs:60-64`). De uitleg zonder archief noemt een opdracht met een vaste map op de server (`overstap.mjs:63`).
- **Gegevens:** leest `instelling`, `klant`, `project`, `uur`, `tarief`, `care_contract`, `factuur_teller`, `harvest_factuur`.
- **Toets:** `toets.mjs:2679-2695` (alle punten bestaan, `klaar`, `bewerk` bij een klant zonder adres en een project zonder tarief; weg na invullen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `BEDRIJF`, klanten, tarief, care, nummering | `overstap.mjs:8`, `overstap.mjs:24`, `overstap.mjs:34`, `overstap.mjs:42`, `overstap.mjs:61` |
