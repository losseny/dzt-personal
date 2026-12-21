# VRL-02 Mijn verlof: het jaaroverzicht

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker ziet per jaar zijn verlofrecht, wat opgenomen en ingepland is, wat er nog over is, wat nog aangevraagd staat, zijn saldo overuren en zijn vrije uren. Met een jaarkiezer kiest hij het jaar.
- **Stand in v1:** flag `verlof` (true) voor de eigenaar; voor het team achter `verlof.team` (false) (`verlof/routes.mjs:143`, `migraties/1550-verlof.sql:53-56`).
- **Wie:** iedereen voor wie Verlof aan staat (VRL-01), alleen voor zichzelf.
- **Schermen:** Uren-app › Verlof, blok "Mijn verlof <jaar>" met zeven tegels (`urenapp/urenapp.js:1595`, `urenapp/urenapp.js:1524-1534`). Het blok staat er alleen als er een HR-map is (`eigen = !!d.medewerker`, `urenapp/urenapp.js:1583`); zonder HR-map en zonder eigenaarschap de tekst dat er nog geen HR-map met contracturen is (`urenapp/urenapp.js:1603`, naam niet overgenomen).
- **Routes, functie of taak:** `GET /api/verlof` zonder `week` en zonder `wie`, met optioneel `jaar` (`verlof/routes.mjs:172-195`, het deel `persoon` op `verlof/routes.mjs:183`); de rekenregel `overzicht` (`verlof/routes.mjs:65-84`).
- **Regels:** `jaar` is standaard het huidige jaar in Europe/Amsterdam en ligt tussen 2026 en 2100 (`verlof/routes.mjs:144`, `verlof/routes.mjs:174`, `verlof/routes.mjs:177`). De jaarkiezer biedt 2026 tot volgend jaar (`urenapp/urenapp.js:1573-1577`). Alleen `aangevraagd` en `goedgekeurd` tellen (`verlof/routes.mjs:71`). Per soort drie bakken: `opgenomen` (goedgekeurd tot en met vandaag), `ingepland` (goedgekeurd na vandaag), `aangevraagd` (`verlof/routes.mjs:62`, `verlof/routes.mjs:76-77`). Vrije uren van het saldo hebben een eigen bak `vrij_saldo` (`verlof/routes.mjs:72`). Alleen dagen in het gekozen jaar tellen; een vakantie over de jaarwissel wordt verdeeld (`verlof/routes.mjs:75`). `over` = recht min opgenomen en ingepland van vakantie en vrije uren, zonder die van het saldo (`verlof/routes.mjs:80-81`). `saldo` telt over alle jaren (`verlof/routes.mjs:82`, VRL-13). De tegels: Verlofrecht, Opgenomen, Ingepland, Nog over, Aangevraagd, Overuren (saldo), Vrije uren; uren als `u:mm` en waar een dag bekend is ook in dagen (`urenapp/urenapp.js:1513-1514`, `urenapp/urenapp.js:1526-1533`). Het antwoord bevat ook `medewerker`, `rijen` en `weken` (`verlof/routes.mjs:162-166`).
- **Gegevens:** leest `verlof`, `hr_medewerker`, `uur` (voor `weken`), `feature_flag`.
- **Toets:** `verlof/toets.mjs:24-38` (overzicht, over, saldo, recht uit HR, jaarwissel); `verlof/toets.mjs:136-141` (het team ziet alleen zichzelf).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `overzicht`, `persoon`, `medewerker`, `rijenVan` | `verlof/routes.mjs:65`, `verlof/routes.mjs:162`, `verlof/routes.mjs:145`, `verlof/routes.mjs:146` |
| `toonVerlof`, `vOverzicht`, `vJaarKiezer` | `urenapp/urenapp.js:1578`, `urenapp/urenapp.js:1524`, `urenapp/urenapp.js:1575` |
