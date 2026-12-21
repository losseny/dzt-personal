# MKT-28 Renderen in formaten en talen

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van de geknipte video nieuwe mp4's maken in een of meer formaten (9:16, 1:1, 16:9), met Nederlandse of Engelse ondertitels en het logo rechtsboven.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). `[gecontroleerd]`.
- **Wie:** de eigenaar vraagt de render; de ronde maakt hem (MKT-33).
- **Schermen:** het blok Renderen in de editor: vinkjes voor formaat (standaard 9:16) en taal (Engels alleen als de vertaling past) en de knop Renderen (`content/scherm.js:244-256`); tijdens het renderen ververst het scherm elke 8000 ms (`content/scherm.js:274`).
- **Routes, functie of taak:** `POST /api/content/:id/render` (`content/routes.mjs:83-98`); `contentRonde` (`content/routes.mjs:230-242`); `render` (`content/media.mjs:80-95`), `ass` (`content/kern.mjs:102-118`), `filter` (`content/kern.mjs:125-135`).
- **Regels:**
  - Renderen kan bij status `review` of `klaar` zolang het origineel er is (`content/routes.mjs:87`); talen `nl` en `en`, Engels alleen met een passende vertaling (`content/routes.mjs:88-90`); formaten uit `FORMATEN` (`content/routes.mjs:91-92`, `content/kern.mjs:12`). Elke combinatie wordt een sleutel zoals `9x16` of `9x16-en` (`content/routes.mjs:93`, `content/routes.mjs:32-33`). Een nieuwe render vervangt de oude van die sleutel; de andere blijven (`content/routes.mjs:94-96`).
  - De ronde rendert één sleutel per keer en zet de status op `klaar` als er niets meer te renderen is (`content/routes.mjs:230-242`).
  - Beeld naar 30 fps, de bewaarde stukken met `select`, bijgesneden op het midden, geschaald, het logo rechtsboven en de ondertitels erin; geluid per stuk met een fade van 5 ms (`content/kern.mjs:120-135`). Ondertitels als ASS: Poppins vet, het gesproken woord kleurt mee; een Engelse regel in één keer wit (`content/kern.mjs:101-118`). x264 `veryfast`, crf 21, AAC 160 kbit/s (`content/media.mjs:91-93`).
  - Logo en lettertypen komen uit `offertekit/assets/` (`content/media.mjs:15-17`); staan de lettertypen op een andere schijf dan de video, dan de fout `content_fonts_andere_schijf` (`content/media.mjs:88-89`). Is alles weggeknipt: `content_alles_geknipt` (`content/media.mjs:83`); Engels zonder regels: `content_geen_vertaling` (`content/media.mjs:85`).
- **Gegevens:** schrijft `content_item` (`status`, `te_renderen`, `renders` met de grootte in bytes, `fout_code`); schrijft `<id>/<sleutel>.mp4` en `<sleutel>.ass` op schijf.
- **Toets:** `content/toets.mjs:161` (met nep-render, `content/toets.mjs:1-2`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/content/:id/render'`, `isRender` | `content/routes.mjs:83`, `content/routes.mjs:33` |
| `render`, `ass`, `filter`, `FORMATEN` | `content/media.mjs:80`, `content/kern.mjs:102`, `content/kern.mjs:125`, `content/kern.mjs:12` |
