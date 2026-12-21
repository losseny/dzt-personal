# OFF-16 Algemene voorwaarden achter de offerte

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** achter elke PDF uit de kit komen de pagina's van de algemene voorwaarden. Die PDF wordt los gemaakt met een script uit een
  tekstbestand, in de huisstijl en in twee kolommen.
- **Stand in v1:** aan, zolang het bestand bestaat (`offerte_pdf.py:100`). `[gecontroleerd]`.
- **Wie:** niemand apart: het gebeurt bij elke PDF uit de kit (OFF-15). Het script draait iemand met toegang tot de machine `[onbekend]` wie.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `offerte_pdf.py:98-105` voegt `voorwaarden/algemene-voorwaarden-v1-1.pdf` toe; het script
  `voorwaarden/maak.py` maakt die PDF met Chrome.
- **Regels:** de voorwaarden komen na de controle van de kit, zodat de paginagrens en de rail alleen over de offerte zelf gaan
  (`offerte_pdf.py:98-99`). Het script leest de eerste drie regels als briefhoofd (naam, adres, KvK en btw) en daarna een titel met `# `;
  anders stopt het (`voorwaarden/maak.py:42-45`). `## ` is een artikel, `n.n. ` een lid (`voorwaarden/maak.py:29-38`). Een oud bestand telt
  niet als gelukt (`voorwaarden/maak.py:69-74`). Een nieuwe versie vraagt BRON en DOEL in het script en de naam in `offerte_pdf.py`
  (`voorwaarden/maak.py:10-11`, `voorwaarden/maak.py:26`, `offerte_pdf.py:36`). Het standaard betalingsschema staat volgens de code in
  artikel 4.2 (`termijnen.mjs:14`); de tekst van dat artikel is niet gelezen `[onbekend]`. De bedrijfsgegevens staan in de tekst zelf
  (`voorwaarden/algemene-voorwaarden-v1-1.txt:1-3`; niet overgenomen).
- **Gegevens:** geen tabellen; bestanden in `voorwaarden/`.
- **Toets:** geen toets gevonden die de voorwaarden in de PDF controleert `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor het toevoegen en het script; de inhoud van de voorwaarden is niet beschreven.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VOORWAARDEN`, het samenvoegen | `offerte_pdf.py:36`, `offerte_pdf.py:100-105` |
| `regel`, `main` | `voorwaarden/maak.py:29`, `voorwaarden/maak.py:41` |
