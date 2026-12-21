# CAR-27 Een rapport heropenen

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een gecontroleerd of goedgekeurd rapport terug op concept. Een goedgekeurde PDF blijft op de klantkaart en in My DZT staan tot iemand hem daar weghaalt.
- **Stand in v1:** aan (`care/rapport.mjs:625-633`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar; voor ieder ander 404 (`care/rapport.mjs:627`).
- **Schermen:** `/carerapport#<id>`, knop Heropen bij een andere stand dan concept, met een waarschuwing over de PDF (`care/rapport-scherm.js:159-160`).
- **Routes, functie of taak:** `POST /api/carerapporten/:id/heropen` (`care/rapport.mjs:626`).
- **Regels:** niet als het al concept is (409) (`care/rapport.mjs:629`). Wist `gecontroleerd_door`, `gecontroleerd_op` en `goedgekeurd_op`; `document_id` blijft staan (`care/rapport.mjs:630`). Audit `care.rapport_heropend` (`care/rapport.mjs:631`). Een moment dat bij goedkeuren op klaar ging, blijft klaar (de route raakt `care_moment` niet, `care/rapport.mjs:626-633`).
- **Gegevens:** schrijft `care_rapport`.
- **Toets:** geen kopregel gevonden die heropenen noemt `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/carerapporten/:id/heropen'` | `care/rapport.mjs:626` |
