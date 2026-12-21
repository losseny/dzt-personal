# KPO-19 System: apparaten per plek, tekening met stippen en modelfoto

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gedocumenteerde apparaten per soort en dek, met plek, locatie, wat er nu hangt, IP, storingen in 12 maanden en totaal, datums van vervanging en de stand; per dek een tekening met stippen; per apparaat een detailpaneel met type, IP, serie, MAC, firmware, beugel, installatie-instructie, kabel en de modelfoto.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#system` (`klantportaal/scherm.js:600-672`); `plekTabel`, `perSoort`, `tekVan` (`klantportaal/scherm.js:130-149`).
- **Routes, functie of taak:** `GET /api/mijn`, deel systeem (`klantportaal/routes.mjs:324-357`); `GET /api/mijntekening/:id` (`klantportaal/routes.mjs:405-411`); `GET /api/mijnmodel/:id` (`klantportaal/routes.mjs:417-426`).
- **Regels:** alle `projectdoc`-rijen behalve soort `document` en `toegang`, met naam, IP, serie, MAC, firmware, beugel en instructie; nooit login, wachtwoord of notitie (`klantportaal/routes.mjs:74-77`, `klantportaal/routes.mjs:324`, `klantportaal/routes.mjs:327-333`). Storingen tellen als reeksen: na 24 uur stilte begint een nieuwe (`klantportaal/routes.mjs:334-340`). Van een vervanging alleen de datum, nooit serie of reden (`klantportaal/routes.mjs:341`, `klantportaal/routes.mjs:350`). Het ticket van een storing alleen als het een ticket van deze klant is in de lijst; wie het oppakt blijft intern (`klantportaal/routes.mjs:342-347`). De tekening en de modelfoto alleen van een project van deze klant, met `cache-control: private, max-age=3600` (`klantportaal/routes.mjs:408-410`, `klantportaal/routes.mjs:420-425`). De modelfoto komt uit `modelFoto` van `werk/projectdoc.mjs`; zonder foto 404 (`klantportaal/routes.mjs:23`, `klantportaal/routes.mjs:423-424`). Een lege kolom valt weg (`klantportaal/scherm.js:131-133`). Op een smal scherm schuift een tik op een stip naar de details (`klantportaal/scherm.js:118`, `klantportaal/scherm.js:620-622`).
- **Gegevens:** leest `projectdoc`, `apparaat`, `apparaat_melding`, `projectdoc_vervanging`, `projectdoc_tekening`, `projectdoc_pin`.
- **Toets:** `klantportaal/toets.mjs:207`, `klantportaal/toets.mjs:212`, `klantportaal/toets.mjs:358`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/mijntekening/:id'`, `'GET /api/mijnmodel/:id'` | `klantportaal/routes.mjs:405`, `klantportaal/routes.mjs:417` |
| `systeem`, `plekTabel`, `storingTekst` | `klantportaal/scherm.js:600`, `:130`, `:125` |
