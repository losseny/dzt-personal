# LRN-31 De stageopdrachten van school invullen en afvinken

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per werkproces van het kwalificatiedossier staat wat school vraagt, de praktijkopdrachten bij DZT, de sessies van de route die meetellen en de onderdelen die de stagiair zelf invult. Elk onderdeel heeft een sjabloon met kopjes; de stagiair schrijft eronder (inspreken mag) en vinkt het onderdeel af als het klaar is.
- **Stand in v1:** aan. Eén stage staat vast in de code, voor één deelnemer op e-mail (`learning/stage.mjs:80-85`; naam en e-mail niet overgenomen) `[gecontroleerd]`.
- **Wie:** de deelnemer schrijft en vinkt; zijn begeleider en de eigenaar lezen mee (RLS, `migraties/1043-learning-stage.sql:14-16`; `learning/routes.mjs:529-531`).
- **Schermen:** de kaart Stage op het startscherm (`learning.js:739-745`); `#stage` en `#stage/<code>` (`learning.js:746-787`).
- **Routes, functie of taak:** `POST /api/learning` met `stagevink` (`learning/routes.mjs:529-540`); `stageMet` in `GET /api/learning` (`learning/routes.mjs:76-83`, `learning/routes.mjs:255`); `STAGE`, `stagePunten`, `PUNT_VORM` (`learning/stage.mjs:80`, `learning/stage.mjs:322-324`).
- **Regels:**
  - Het punt heeft de vorm `B1-K<1-3>-W<1-2>.<nr>` en moet in de stage staan (`learning/routes.mjs:532`, `learning/stage.mjs:323`, `migraties/1043-learning-stage.sql:8`).
  - Alleen wat meekomt verandert: tekst bewaren laat het vinkje staan en andersom; tekst hooguit 40000 tekens (`learning/routes.mjs:533-538`, `learning/stage.mjs:324`).
  - De schil bewaart bij het verlaten van een veld (`learning.js:770`).
  - Een leeg sjabloon telt niet als ingevuld (`learning/stage.mjs:346`).
- **Gegevens:** schrijft `learning.stage` (`klaar`, `afgevinkt_op`, `tekst`).
- **Toets:** `learning/toets.mjs:516`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `STAGE`, `stagePunten`, `PUNT_VORM`, `TEKST_MAX`, `ingevuld` | `learning/stage.mjs:80`, `learning/stage.mjs:322`, `learning/stage.mjs:323`, `learning/stage.mjs:324`, `learning/stage.mjs:346` |
| `case 'stagevink'`, `stageVan`, `stageMet` | `learning/routes.mjs:530`, `learning/routes.mjs:76`, `learning/routes.mjs:77` |
| `stageKaart`, `stageScherm` | `learning.js:739`, `learning.js:746` |
