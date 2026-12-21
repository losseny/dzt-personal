# PRV-17 Groei: een punt van de afvinklijst vinken

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één punt van de afvinklijst van een stap aan of uit zetten met één tik, met Ongedaan.
- **Stand in v1:** achter de flag `cc.groei` (false, `migraties/605-groei.sql:74`).
- **Wie:** de eigenaar; ook via de tool `groei_vinken` in het eigen gesprek (PRV-20).
- **Schermen:** Command `#groei`, de leesstand van een stap (`app.js:9462`).
- **Routes, functie of taak:** `POST /api/groei` met `{ vink: { id, punt, af } }` (`groei/routes.mjs:212-220`).
- **Regels:**
  - Precies de sleutels `id`, `punt` en `af` (`groei/routes.mjs:213`); het punt moet in de lijst staan (`groei/routes.mjs:216`).
  - Zonder `row_version`: het zet een vaste stand, zodat twee snelle tikken of Ongedaan geen 409 geven; alleen dat ene punt verandert
    (`groei/routes.mjs:210-211`, `groei/routes.mjs:217-218`).
  - De stap krijgt wel een nieuwe `row_version` (`groei/routes.mjs:217`).
- **Gegevens:** schrijft `personal_groei.stap` (kolom `lijst`).
- **Toets:** `groei/toets.mjs:206`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'vink'` | `groei/routes.mjs:212` |
| `doe({ vink })` in de leesstand | `app.js:9462` |
