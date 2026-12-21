# Harvest en overstap: toetsen

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs` | ja (`package.json:18`) | De runtime kan `app.import` niet gebruiken (`toets.mjs:86-89`); de import met een nep-Harvest in de vorm van v2, met paginering, tellingen, tarieven per project en per taak, het portaal als bron voor klant en project, geen dubbele uren, een vergrendelde regel bijwerken en geen nieuwe versie als niets verandert (`toets.mjs:94-136`); `rolUitHarvest` (`toets.mjs:137`, `toets.mjs:144-146`); `factuurRij` en `hoogsteNummer` (`toets.mjs:138-143`); migratie 008 (`toets.mjs:147-153`); de audit `harvest.import` (`toets.mjs:154`); een vaste week en regels van het portaal blijven ongemoeid (`toets.mjs:534-542`); geen nummer zonder archief en `harvestUitArchief` met lege lijst, dubbel nummer en betaald in het portaal (`toets.mjs:660-675`, `toets.mjs:707-721`); de overstapcheck met rechten, punten, `klaar` en `bewerk` (`toets.mjs:2676-2696`) |
| `portaal/toets.mjs` | ja (`package.json:18`) | `GET /api/overstap` bestaat niet op het portaal, ook niet voor de eigenaar (`portaal/toets.mjs:39-43`) |

Wat de toetsen niet dekken, voor zover te zien: `importeerFacturen` en de ronde `harvest-facturen`; het wachten bij 429 en de tijdgrens van `maakHaal`; de opdrachtregel met `--van`, `--project` en `--facturen`; `scripts/harvest-afkoppelen.mjs`; het blok Overstap in de browser. De toetsblokken zijn op hun kopregels en de genoemde beweringen gelezen, niet elke regel.
