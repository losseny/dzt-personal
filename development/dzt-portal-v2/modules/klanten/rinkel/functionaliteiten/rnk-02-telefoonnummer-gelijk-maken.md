# RNK-02 Een telefoonnummer gelijk maken

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een telefoonnummer in welke schrijfwijze ook wordt een reeks cijfers in internationale vorm zonder `+`, zodat het nummer van de
  beller te vergelijken is met de nummers van klanten en contactpersonen.
- **Stand in v1:** aan; een pure functie zonder flag (`rinkel/kern.mjs:6-11`).
- **Wie:** niet van toepassing.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `normaal(nr)` (`rinkel/kern.mjs:6`), gebruikt door `wieBelt` (`rinkel/kern.mjs:18`, `rinkel/kern.mjs:23`, `rinkel/kern.mjs:26`).
- **Regels:**
  - `(0)` wordt eerst weggehaald, daarna alles wat geen cijfer is (`rinkel/kern.mjs:7`).
  - Begint het met `00`, dan gaan die twee eraf; begint het met één `0`, dan wordt die `31` (`rinkel/kern.mjs:8-9`). Elk ander begin blijft
    zoals het is.
  - Alleen 8 tot en met 15 cijfers geven een nummer; anders `null` (`rinkel/kern.mjs:10`).
- **Gegevens:** geen.
- **Toets:** `rinkel/toets.mjs:6-9`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `normaal` | `rinkel/kern.mjs:6` |
