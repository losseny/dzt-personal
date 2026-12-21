# Inkoop: verschillen tussen documentatie en code

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

`CLAUDE.md` in de repo heeft geen sectie over inkoopfacturen; de code verwijst naar de root-`CLAUDE.md` buiten de repo
(`inkoop/inkoop.mjs:2`, `inkoop/exact.mjs:5`). De verschillen hieronder komen daarom vooral uit commentaar in de code en de migraties.

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `migraties/1059-inkoopfactuur.sql:2-3`: er gaat niets naar Exact, niets naar buiten, Gmail verandert niet | Sinds 1314 gaat een betaalde factuur naar Exact en verplaatst de server labels in Gmail (`inkoop/exact.mjs:67-106`, `inkoop/exact.mjs:116-162`). Het commentaar van het scherm zegt nog "Niets naar buiten, niets naar Exact" (`sales/schermen.js:1565`); de tekst op het scherm noemt de Exact-mail wel (`sales/schermen.js:1795`) |
| `mail/acties.mjs:331` en `scripts/mail.mjs:119`: de haak legt de factuurmail vast; met `aan` komen nieuwe facturen in de lijst | De haak legt sinds 20 november 2026 alleen in de schaduw vast, ook op `aan` (`inkoop/inkoop.mjs:94-96`); zichtbare rijen komen uit de labelronde |
| `inkoop/inkoop.mjs:239`: de status zetten met `factuur.betaling` "(admin en finance)" | Alleen het account van de eigenaar houdt de geldrechten (`server.mjs:321-322`, `server.mjs:524`) |
| `migraties/1234-inkoop-betalen.sql:3`: een batch is altijd van één entiteit | Elke batch gaat van de eerste entiteit, ook voor een factuur op naam van de tweede; de entiteit is informatie (`inkoop/inkoop.mjs:341-345`) |
| `migraties/1234-inkoop-betalen.sql:16`: sleutel van `inkoop_leverancier` is het afzenderdomein, anders de naam in kleine letters | De sleutel is de naam in kleine letters plus `@` plus het domein (`inkoop/inkoop.mjs:21`, `inkoop/inkoop.mjs:316-317`) |
| `migraties/1059-inkoopfactuur.sql:5`: `bedrag_cent` blijft leeg tot de code het uit de PDF leest | Het bedrag komt ook uit de invoer van de eigenaar (`inkoop/inkoop.mjs:291`, `inkoop/inkoop.mjs:302`) |
| `migraties/1315-verkoop-exact.sql:1`: verkoopfacturen vanaf 1 januari 2027 | `VERKOOP_VANAF` is `2026-11-27` (`inkoop/exact.mjs:180`); ook betaald zetten telt sinds `2026-12-04` (`inkoop/exact.mjs:179`) |
| `CLAUDE.md:315-316`: de verzending naar Exact blijft de regel bij verstuurd; of dat ook bij betaald moet, noemt het een open vraag van de eigenaar | Betaald zetten stuurt ook (`inkoop/exact.mjs:173-178`, `inkoop/exact.mjs:198`) |
| `docs/ontwerp-exact-doorsturen.md:1-3`, `:17`, `:194-195`: een module `exact/` met concepten in Gmail die de eigenaar zelf verstuurt, tabellen `exact_bestemming`, `npm run exact` | Die module is weg (`CLAUDE.md:1132-1135`). De huidige code verstuurt zelf via de relay, slaat de stand op in `inkoop_exact` en zet het adres met `node inkoop/exact.mjs` (`inkoop/exact.mjs:99`, `migraties/1314-inkoop-exact.sql:9`, `inkoop/exact.mjs:229-230`) |
| `inkoop/exact.mjs:8`: het adres eindigt op het domein `inkoop.exactonline.nl` | Ook `.be` wordt geaccepteerd (`inkoop/exact.mjs:25`) |

Niet als verschil gevonden: de wachttijd van 15 seconden, één mail per factuur, de labels op exacte naam, alleen lege velden uit de
PDF en de vaste ontvanger komen in het commentaar en de code overeen.
