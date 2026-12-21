# HOM-48 Concepten: mailvoorstellen in Gmail zetten, aanpassen of weghalen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De eigenaar ziet de mailvoorstellen die op zijn klik wachten en kiest per voorstel Zet in Gmail, Aanpassen of Weg.
- **Stand in v1:** aan (`portaal/portaal.js:2061-2126`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:2791`).
- **Schermen:** `/#concepten` en `/#voorstellen`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/v1/concepten`, `POST /api/v1/drafts/:id/gmail`, `POST /api/v1/drafts/:id/discard`, `PATCH /api/v1/drafts/:id`, `POST /api/v1/concepten/herschrijf` (`portaal/portaal.js:2067`, `portaal/portaal.js:2077`, `portaal/portaal.js:2084`, `portaal/portaal.js:2094`, `portaal/portaal.js:2101`).
- **Regels:** Er is op een voorstel geen knop om te versturen (`portaal/portaal.js:2106`). Weg vraagt een bevestiging (`portaal/portaal.js:2082`). Aanpassen staat er niet bij een privévoorstel (`portaal/portaal.js:2089`). Herschrijf vraagt het model om een nieuwe tekst; die wordt pas bewaard met Bewaar (`portaal/portaal.js:2092-2103`). Bewaren en weghalen sturen de revisie mee; bij een conflict wordt de lijst ververst (`portaal/portaal.js:2084-2085`, `portaal/portaal.js:2094-2095`). Verborgen voorstellen staan er niet (`portaal/portaal.js:2068`). Bij 60 of meer voorstellen staat er een regel dat het de eerste 60 zijn (`portaal/portaal.js:2126`).
- **Gegevens:** Leest en schrijft via de mailmodule.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorstellenScherm`, `kaart` | `portaal/portaal.js:2061`, `portaal/portaal.js:2071` |
| `VOORSTEL_FOUT`, `naWeg` | `portaal/portaal.js:1952`, `portaal/portaal.js:1975` |
