# VSL-08 Webversie voor oude verslagen

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eenmalig script geeft een verslag van vóór migratie 1246 alsnog zijn HTML, zodat My DZT het als webpagina kan tonen. Het maakt de HTML opnieuw uit de notitie en zet die alleen als de tekst van de nieuwe PDF gelijk is aan die van de oude PDF (`verslag/webversie.mjs:1-3`).
- **Stand in v1:** script, met de hand te starten; zonder `--schrijf` een proef die niets schrijft (`verslag/webversie.mjs:4-5`, `verslag/webversie.mjs:18`). Of het in productie gedraaid is, staat alleen in `CLAUDE.md:2942-2943` `[alleen documentatie]`.
- **Wie:** wie het script op de server start; het opent de database als eigenaar (`verslag/webversie.mjs:19`).
- **Schermen:** geen scherm; uitvoer in de terminal met alleen ids (`verslag/webversie.mjs:30-32`).
- **Routes, functie of taak:** `node verslag/webversie.mjs [--schrijf]`.
- **Regels:** het neemt `klant_document` met bron `verslag` en zonder HTML (`verslag/webversie.mjs:20-23`). De deelnemers komen uit de tekst van de oude PDF, gezocht met een patroon op het label met letterafstand (`verslag/webversie.mjs:25`, `verslag/webversie.mjs:28`). De tekst van een PDF leest het met `pymupdf` in een Python-proces (`verslag/webversie.mjs:12-14`). Vergeleken wordt na het samenvoegen van witruimte (`verslag/webversie.mjs:15`, `verslag/webversie.mjs:29`). Met `--schrijf` en een gelijke tekst wordt de HTML gezet, alleen als die nog leeg is (`verslag/webversie.mjs:29`). Afwijkend: het document blijft zonder webversie (`verslag/webversie.mjs:30`).
- **Gegevens:** leest `klant_document`, `wispr_meeting`, `notitie`, `project`, `klant`; schrijft `klant_document.html`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor wat het script doet.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Selectie, vergelijking en schrijven | `verslag/webversie.mjs:20-31` |
| PDF-tekst via Python | `verslag/webversie.mjs:12-14` |
