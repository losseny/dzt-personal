# SCH-50 De vaste kopieën van `dzt-style` bijwerken en controleren

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het portaal heeft vaste kopieën van bestanden uit de repo `dzt-style`. Een script neemt ze byte voor byte over uit een lokale checkout en legt de sha256 vast; een tweede stand van het script controleert of elke kopie nog gelijk is.
- **Stand in v1:** aan; een script op de opdrachtregel, geen deel van de server (`huisstijl/bijwerken.mjs:35`). `[gecontroleerd]`.
- **Wie:** wie op de machine het script kan draaien; geen rechtencontrole in de code.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `node huisstijl/bijwerken.mjs <pad> [--commit <hash>]` en `node huisstijl/bijwerken.mjs --controleer` (`huisstijl/bijwerken.mjs:5-6`); `npm run huisstijl:bijwerken` (`package.json:161`). De functie `controleer` (`huisstijl/bijwerken.mjs:24-33`).
- **Regels:** `huisstijl/bron.json` noemt de repo, de commit, de datum van overnemen en negen kopieën met elk het pad in het portaal, het pad in `dzt-style` en de sha256 (`huisstijl/bron.json:3-52`). De kopieën zijn `huisstijl/regels.md`, `huisstijl/merkspec.md`, `huisstijl/voorbeeld-roadmap.html`, `care/rapport.css`, `dzt-app.css`, `docs/dzt-stijl-norm.md`, twee logo's in `offertekit/assets/` en `huisstijl/mail-maak.mjs.txt` (`huisstijl/bron.json:8-50`). Bijwerken eist dat de map `brand/DZT-BRAND-SPEC.md` bevat (`huisstijl/bijwerken.mjs:43`); ontbreekt een bronbestand, dan stopt het met exitcode 1 (`huisstijl/bijwerken.mjs:52`). Het schrijft de nieuwe sha256, de commit (alleen met `--commit`) en de datum van vandaag (`huisstijl/bijwerken.mjs:54-58`). `--controleer` geeft exitcode 1 bij een ontbrekende of afwijkende kopie (`huisstijl/bijwerken.mjs:29-30`, `huisstijl/bijwerken.mjs:40`). Het script gebruikt geen netwerk (`huisstijl/bijwerken.mjs:11`). `mail-maak.mjs.txt` is een kopie die niet wordt uitgevoerd (`huisstijl/mail.mjs:4-5`).
- **Gegevens:** geen tabel; `huisstijl/bron.json`.
- **Toets:** `huisstijl/toets.mjs:22` (elke kopie gelijk aan `bron.json`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `controleer` | `huisstijl/bijwerken.mjs:24` |
| het bijwerken | `huisstijl/bijwerken.mjs:42-60` |
| `huisstijl/bron.json` | `huisstijl/bron.json:1` |
