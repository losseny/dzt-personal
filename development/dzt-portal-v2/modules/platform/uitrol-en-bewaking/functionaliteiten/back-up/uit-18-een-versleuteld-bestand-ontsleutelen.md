# UIT-18 Een versleuteld bestand ontsleutelen

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `node backup.mjs --ontsleutel <bestand.enc> <uit>` zet een Drive-kopie, het codepakket of een lichte factuurdump om naar het oorspronkelijke bestand, met de wachtwoordzin uit de geheimenstore.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft op een machine waar de geheimenstore de zin kan lezen; niet achter het slot op productie (`backup.mjs:293-298`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; het blok `--ontsleutel` (`backup.mjs:293-298`); `ontsleutelBestand` (`backup.mjs:112-119`).
- **Regels:**
  - Zonder beide paden: de gebruiksregel en exitcode 1 (`backup.mjs:295`).
  - Het bestand moet met `DZTU1` beginnen en minstens 49 bytes hebben, anders "geen DZT Uren-back-up" (`backup.mjs:113-114`).
  - Ontsleutelen gaat in stukken; bij een verkeerde zin of een beschadigd bestand wordt het halve uitvoerbestand weggehaald (`backup.mjs:117-118`).
  - Er is ook een variant in het geheugen, `ontsleutel` (`backup.mjs:103-109`).
- **Gegevens:** geen tabellen.
- **Toets:** `backup.mjs:359-366`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok `--ontsleutel` | `backup.mjs:293` |
| `ontsleutelBestand`, `ontsleutel` | `backup.mjs:112`, `backup.mjs:103` |
