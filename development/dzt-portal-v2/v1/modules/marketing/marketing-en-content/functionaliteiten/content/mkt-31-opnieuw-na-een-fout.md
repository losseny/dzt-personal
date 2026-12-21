# MKT-31 Opnieuw na een fout

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een mislukt uitschrijven of renderen de video terugzetten: naar de editor als er al woorden zijn, anders weer in de rij.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). `[gecontroleerd]`.
- **Wie:** de eigenaar.
- **Schermen:** knop Opnieuw proberen als er nog geen woorden zijn (`content/scherm.js:153-155`); knop Terug naar de editor na een mislukte render (`content/scherm.js:264-265`). De fouttekst komt uit `FOUT` (`content/scherm.js:16-21`).
- **Routes, functie of taak:** `POST /api/content/:id/opnieuw` (`content/routes.mjs:119-127`).
- **Regels:** alleen bij status `fout` en als het origineel er nog is (`content/routes.mjs:123`). Met woorden wordt de status `review`, zonder `wacht`; `te_renderen` en `fout_code` worden leeg (`content/routes.mjs:124-125`).
- **Gegevens:** schrijft `content_item`.
- **Toets:** `content/toets.mjs:190`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/content/:id/opnieuw'` | `content/routes.mjs:119` |
| `foutTekst` | `content/scherm.js:21` |
