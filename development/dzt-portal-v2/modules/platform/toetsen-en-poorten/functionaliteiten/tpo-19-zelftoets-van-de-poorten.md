# TPO-19 Zelftoets van de poorten

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de bouwpoort en de SQL-poort toetsen bij elke start eerst hun eigen regels op vaste voorbeelden. Klopt een regel niet, dan stopt het bestand met een fout voordat het iets keurt.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; draait bij elke start van `bouwpoort.mjs` en `sql-poort.mjs`.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de blokken `bouwpoort.mjs:48-57` en `sql-poort.mjs:99-109`.
- **Regels:**
  - Bouwpoort: `keurMigraties` krijgt zes namen met een foute naam, een dubbel nummer, een terugdraaiscript zonder migratie en een migratie met `-- geen-terug:`. Er moeten precies drie fouten uitkomen (`bouwpoort.mjs:50-54`).
  - Bouwpoort: `datums` krijgt drie regels tekst met een regel `klok-ok` en een datum zonder voorloopnul. Het antwoord moet precies twee datums zijn (`bouwpoort.mjs:55-56`).
  - SQL-poort: `invoegingen` krijgt één regel code met geneste template literals, een gewone tekst zonder SQL en SQL in een variabele. Het antwoord moet precies zes uitdrukkingen zijn (`sql-poort.mjs:101-103`).
  - SQL-poort: acht voorbeelden moeten een constante zijn en tien niet (`sql-poort.mjs:104-108`).
  - De blokken staan buiten de voorwaarde `alsScript` en draaien dus ook als een ander bestand de poort importeert (`bouwpoort.mjs:48-59`, `sql-poort.mjs:99-112`). De telling en het stoppen van het proces gebeuren alleen als script (`sql-poort.mjs:111-113`, `bouwpoort.mjs:59-60`).
  - De poorten exporteren `NAAM`, `keurMigraties`, `datums` (`bouwpoort.mjs:15`, `bouwpoort.mjs:19`, `bouwpoort.mjs:37`) en `invoegingen`, `isConstante` (`sql-poort.mjs:18`, `sql-poort.mjs:69`). In de `.mjs`-bestanden van de repo is geen import van `bouwpoort.mjs` of `sql-poort.mjs` gevonden (eigen zoekactie op 20 december 2026).
- **Gegevens:** geen.
- **Toets:** dit is de toets.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Zelftoets van de bouwpoort | `bouwpoort.mjs:48-57` |
| Zelftoets van de SQL-poort | `sql-poort.mjs:99-109` |
| `alsScript` | `bouwpoort.mjs:59`, `sql-poort.mjs:112` |
