# HR en offboarding: open vragen

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor Dennie of Losseny

1. Is Offboarding na de laatste werkdag nog in gebruik, of mag de uurlijkse lezing stoppen? (knelpunt 2)
2. Komt er een tweede offboarding en moet die dan in dezelfde vorm? (knelpunt 1)
3. Moeten de cijfers van HR naar Claude mogen, gezien het commentaar "nooit naar een model" in `hr/cijfers.mjs:4`? (zie [verschillen](verschillen-documentatie-en-code.md))
4. Hoort de keuring op BSN en IBAN ook in de routes en het scherm, of alleen in de MCP-tool? (knelpunt 8)
5. Welke bewaartermijn geldt voor HR-gegevens en bestanden? (knelpunt 10)
6. "Files telt nog niet mee (de tabel heeft er geen kolom voor; nog te verifiëren met Dennie)" (`CLAUDE.md:1862`): is dat nagevraagd?

## Buiten de code

7. De stand in productie: hoeveel mappen en items er zijn, of de scripts `hr-vul` en `hr-plusmin` zijn gedraaid en wat de Notion-pagina nu bevat.
8. Of de geplande taak "voortgangscheck van de offboarding" (`CLAUDE.md:1864-1865`) bestaat en wat hij doet.
9. Of het geheim `notion-cc` in productie staat en de pagina mag lezen en schrijven.
10. De stand van het tweede slot van de eigenaar (`uit`, `schaduw` of `aan`) in productie (`eigenaarslot/slot.mjs:15`).

## Niet onderzocht

11. Wat `leesOpenWerk`, `perPersoon` en `seizoenStand` precies tellen en welke tabellen ze lezen.
12. Hoe de lokale MCP (`mcp.mjs`) en de scripts zich bij de server als eigenaar melden.
13. Of `verlof/toets.mjs`, `eigenaarslot/toets.mjs`, `portaal/toets.mjs` en `zoek/toets.mjs` in de keten staan.
14. De inhoud van `offboarding/fixture-pagina.json` (bewust niet gelezen: HR-inhoud).
