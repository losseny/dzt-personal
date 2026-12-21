# Toetsen en poorten: toetsen

**Module:** [Toetsen en poorten](toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Deze module is zelf het toetsgereedschap. Hieronder staat welke toets de bestanden van de module dekt.

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| Zelftoets in `bouwpoort.mjs` (`bouwpoort.mjs:48-57`) | ja, bij elke start van de eerste stap (`package.json:17`) | `keurMigraties`: foute naam, dubbel nummer, terugdraaiscript zonder migratie, `-- geen-terug:` en de grens `vanaf`. `datums`: een gewone datum, een regel met `klok-ok`, een datum zonder voorloopnul, een datum met tijd |
| Zelftoets in `sql-poort.mjs` (`sql-poort.mjs:99-109`) | ja, bij elke start van de derde stap (`package.json:18`) | `invoegingen`: `.query(` met geneste template literals, SQL in een variabele, gewone tekst die geen SQL is. `isConstante`: acht voorbeelden wel en tien niet |
| `toets.mjs` | ja (`package.json:18`) | Gebruikt `toetsDatabase({ leeg: true })` (`toets.mjs:15`) en toetst `migreer` vanaf een oude stand (`toets.mjs:37-68`). Wat de overige blokken dekken staat bij de modules; de lijst van blokken staat in [TPO-22](functionaliteiten/tpo-22-de-hoofdtoets-de-blokken.md) |

Wat de toetsen niet dekken, voor zover te zien:

- `toets-keten.mjs`: geen toets gevonden voor `--vanaf`, `--alleen`, `--hervat`, de versiecontrole of het tijdenlog.
- `toets-slot.mjs`: geen toets gevonden voor het pakken, het weesslot of de wachttijd.
- `toetsdb.mjs`: geen toets gevonden die het aanmaken van het cluster, het sjabloon, de terugval naar een lege database of het opruimen op zichzelf nagaat. De andere toetsen gebruiken het wel bij elke run.
- Het deel van `migreer` voor een kopie van het sjabloon (`db.mjs:98-103`): geen toets gevonden die het rechtstreeks nagaat; `toets.mjs` begint leeg en raakt dit deel niet (`toets.mjs:15`).
- De scriptdelen van de poorten (het lezen van `git ls-files`, de vergelijking met de nulmeting, `--vastleggen`, de waarschuwing binnen 14 dagen): niet gedekt door de zelftoetsen, die alleen de functies aanroepen.

Er is gezocht op imports van `bouwpoort.mjs` en `sql-poort.mjs` in de `.mjs`-bestanden en op de namen `toets-slot` en `toets-keten` in de repo; de andere toetsbestanden zijn niet regel voor regel gelezen.
