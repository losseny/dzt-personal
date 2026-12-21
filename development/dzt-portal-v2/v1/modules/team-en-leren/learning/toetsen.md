# Learning: toetsen

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `learning/toets.mjs` (`npm run toets:learning`) | ja (`package.json:18`) | Tegen het gedeelde toetscluster, met nepmodellen (`learning/toets.mjs:1-4`, `learning/toets.mjs:10-12`). Blokken: de pure delen (`:24`); plaatjes en filmpjes (`:34`); Groei nooit in Learning (`:77`); de vijf vragen en de keuring (`:84-171`); uit (`:205`); toegang (`:227`); de stagiair en zijn uren (`:234`); medewerker op een stagiairsroute (`:281`); een lerende (`:289`); de batch (`:298`); overslaan en volgorde (`:316`, `:321`); per week (`:328`); lezen, antwoorden en vragen (`:371`); geen reflectie voor anderen en RLS (`:383`, `:388`); meekijken (`:402`); Groei en de CEO-route (`:418`, `:424`, `:436`); Week 0 (`:449`); onboarding (`:461`); inleveren en beoordelen (`:474`); de agent (`:507`); stage (`:516`); losse opdracht (`:559`); vijf vragen bij een stuk (`:628`); het dagplan (`:701`); de herinnering (`:778`); het scherm-blok en de MCP-tool (`:856`); de host-schil (`:872`); de kennisbank (`:895`); Je dag per rol (`:1091`); weer uit (`:1202`) |
| `learning/toets-aanpassen.mjs` | ja (`package.json:18`) | Aanpassen zonder echte database: `keurAanpassing`, `kernVan`, `metVersieregel` en de route met nepmodellen (`learning/toets-aanpassen.mjs:1-4`) |

Alleen de kopregels van de blokken zijn gelezen, niet elke bewering.

## Wat de toetsen niet dekken, voor zover te zien

- De schil `learning.js` heeft geen eigen toets: navigatie, meekijken in de schil, het zoeken in de kennisbank met synoniemen, Offline beschikbaar en de microfoon (geen blok gevonden in `learning/toets.mjs`).
- `learning/sw.js` wordt alleen gelezen door `portaal/toets.mjs:465` (module Home).
- De opdrachtregel `scripts/learning.mjs` heeft geen toets; de tegenstrijdigheid rond `basis` (zie [knelpunten](knelpunten.md)) valt daardoor niet op.
- De weekronde (`weekRonde`) zelf: `learning/toets.mjs:328` toetst `weekPlan` en de batch per week; of `weekRonde` met de vrijdagregel en `learning_weekbatch` wordt getoetst, is niet gezien `[onbekend]`.
- De herhaling (`herhaalVoor` en de handeling `herhaal`): geen eigen blok gezien `[onbekend]`.
- De laatste Notion-import tegen een echte Notion niet; alleen met een nep (`learning/toets.mjs:911-920`).
- `leren/motor.mjs` heeft geen eigen toetsbestand; de functies worden via de keuring getoetst.
