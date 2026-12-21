# KTH-29 De voortgang van een melding

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke melding rekent de server een stap van de voortgangsbalk uit (gemeld, bekeken, besluit, bouw, live, af of niet), de dag van afronden en de versie van de release die de melding oplost. De melder en de eigenaar zien dezelfde balk.
- **Stand in v1:** aan; onderdeel van de kolommen van `GET /api/feedback` (`kantoor/feedback.mjs:145-153`). `[gecontroleerd]`.
- **Wie:** wie de melding mag lezen (KTH-23, KTH-25).
- **Schermen:** de balk in de schil van het portaal (`dzt-schil.js:69` en verder, module schil-en-home); Feedback in het portaal.
- **Routes, functie of taak:** `KOLOMMEN` in `GET /api/feedback` (`kantoor/feedback.mjs:145-153`).
- **Regels:** `niet` bij stand niet; bij klaar `live` met een commit van Claude en anders `af`; `bouw` als `uitvoer_op` gezet is; `besluit` bij opgepakt met een besluit; `bekeken` als er een oordeel, een indeling of een andere stand dan nieuw is; anders `gemeld` (`kantoor/feedback.mjs:150-152`). De versie is die van de eerste release met dit id in `release.feedback` (`kantoor/feedback.mjs:153`). `klaar_dag` is de dag van het oordeel van Claude (`kantoor/feedback.mjs:147`). Alleen de stap, nooit de tekst van het besluit (`kantoor/feedback.mjs:149`).
- **Gegevens:** leest `feedback`, `release` (`migraties/1199-releases.sql:16`, `migraties/1199-releases.sql:25`).
- **Toets:** `releases/toets.mjs:70-91`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `fase`, `versie` in `KOLOMMEN` | `kantoor/feedback.mjs:150`, `kantoor/feedback.mjs:153` |
