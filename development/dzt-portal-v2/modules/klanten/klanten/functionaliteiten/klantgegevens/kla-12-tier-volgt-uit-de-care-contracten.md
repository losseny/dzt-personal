# KLA-12 Tier volgt uit de Care-contracten

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de tier van een klant is Care als er een lopend Care-contract is, ook via de integrator. Een opgeslagen tier met "Care" zonder contract wordt "Geen contract"; een andere opgeslagen waarde blijft. Met de hand Care zetten kan niet.
- **Stand in v1:** aan, zonder flag. `[gecontroleerd]`.
- **Wie:** iedereen die het profiel ziet; bijwerken zoals KLA-13.
- **Schermen:** Command, tag in de lijst en de kop (`app.js:8865`, `app.js:9125`).
- **Routes, functie of taak:** `tierVan` (`klanten/kern.mjs:40-41`), aangeroepen in `GET /api/klanten` (`klanten/routes.mjs:265`) en `GET /api/klanten/:id` (`klanten/routes.mjs:354`); de weigering in `keurWaarde` (`klanten/crm-schrijf.mjs:52-53`).
- **Regels:** lopend betekent `van` vandaag of eerder en `tot` leeg of vandaag of later, ook een contract van de integrator, nooit bij een demo-klant (`werk/kern.mjs:17-19`); `IS_CARE` is het patroon `/care/i` (`klanten/kern.mjs:40`); de tier `Care` bewaren geeft 400 (`klanten/crm-schrijf.mjs:53`).
- **Gegevens:** leest `care_contract`, `klant`.
- **Toets:** `klanten/toets-crm.mjs:32`, `klanten/toets.mjs:531`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tierVan`, `IS_CARE` | `klanten/kern.mjs:41`, `klanten/kern.mjs:40` |
| `CARE_SQL` | `werk/kern.mjs:17` |
