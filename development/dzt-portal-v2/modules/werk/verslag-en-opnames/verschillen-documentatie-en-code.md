# Verslag en opnames: verschillen tussen documentatie en code

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:1492` (Meetingkaart en notities): "Nog open: ... een Wispr-lezer (keuze G1: pas als hij weer opneemt)" | De Wispr-lezer bestaat (`wispr/lezer.mjs`, taak `wispr` op `server.mjs:2275`). `CLAUDE.md` heeft een eigen sectie voor stemnotities (`CLAUDE.md:553`) maar niet voor de Wispr-lezer of het verslag; alleen losse vermeldingen (`CLAUDE.md:2942`, `CLAUDE.md:3096`) en het handboek (`docs/handboek/moduleoverzicht.md:69`) |
| `scripts/stemnotitie.mjs:23`: de sleutel gaat in "DZT_STEM_SLEUTEL of het systeemvak › Sleutel" | De laptopapp kent geen `DZT_STEM_SLEUTEL` en het systeemvak heeft alleen Wachtrij versturen en Stoppen; de sleutel gaat via `dzt_stem.py instellen` in `config.json` (`stemnotitie/laptop/dzt_stem.py:212-221`, `stemnotitie/laptop/dzt_stem.py:233`). `stemnotitie/laptop/LEESMIJ.md:23-31` beschrijft het wel zoals de code |
| `stemnotitie/kern.mjs:7`: schadelijk is "nooit naar Notion, dossier, model of team" | Of een notitie schadelijk is, beslist het model zelf: de gemaskeerde tekst gaat dus eerst naar het model (`stemnotitie/routes.mjs:86-89`, `stemnotitie/kern.mjs:86`). Daarna blijft een gemarkeerde notitie privé (`stemnotitie/kern.mjs:124`) |
| `wispr/lezer.mjs:7-8`: daarna loopt de bestaande stroom, "elk uur Notion (de notitie en de dossierpagina)" | `server.mjs:2344-2345`: sinds 18 november 2026 geen dossierpagina meer in Notion. Wat de notitiemodule nu naar Notion stuurt, is niet gelezen `[onbekend]` |
| `verslag/verslag.mjs:9`: "Het verslag: een PDF in huisstijl" | Sinds migratie 1246 bewaart het verslag ook de HTML (`verslag/verslag.mjs:159-161`, `migraties/1246-klant-document-html.sql:2-4`); het commentaar noemt alleen de PDF |
| `stemnotitie/laptop/LEESMIJ.md:49`: bij twijfel de melding "Misschien <klant>?" en in de notitie "Koppel aan …" | Klopt; de melding is "Notitie bewaard. Misschien <klant>? Koppel hem in Command." (`stemnotitie/laptop/dzt_stem.py:205`) en de knop "Koppel aan <klant>" (`app.js:2117`) |
| `stemnotitie/fase0-bewijs.md:9`: binnen 10 s in Command | Er staat geen grens van 10 s in de code; de wachttijd van het model is 60 000 ms (`server.mjs:1768`) en de laptop vraagt de uitkomst hooguit 15 keer om de 2 s (`stemnotitie/laptop/dzt_stem.py:196`). De gemeten tijden staan alleen in het bewijs `[alleen documentatie]` |
| `docs/idee-iphone.md:19`: "De pc heeft maar twee kernen" | De code gebruikt twee draden (`DRAADJES = 2`, `idee/spraak.mjs:20`); het aantal kernen van de server staat niet in de code `[alleen documentatie]` |
| `docs/idee-iphone.md:92`: "te groot" is een opname "langer dan ongeveer negen minuten" | De grens in de code is 95 MiB (`idee/kern.mjs:10`); de duur volgt uit het commentaar "~10 MB per minuut" en is geen regel in de code |
| `migraties/1056-verslag.sql:18`: de bron `verslag` zet alleen de code, de route niet | Niet nagegaan in de routes van de klantkaart `[onbekend]` |

Niet als verschil gevonden in de gelezen secties: de route vóór de identiteit, de sleutel per laptop, het maskeren, de drempel van 0,7, de 30 dagen, het audit-spoor van de stemnotities (`CLAUDE.md:553-575` tegen `stemnotitie/`); de werking van de idee-recorder (`docs/idee-iphone.md` tegen `idee/`).
