# Toetsen en poorten: verschillen tussen documentatie en code

**Module:** [Toetsen en poorten](toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie of het commentaar zegt | Wat de code doet |
|---|---|
| Commentaar `toets.mjs:1`: `npm run toets` is de toets van fase 0B | `npm run toets` draait de hele keten via het slot (`package.json:16`); `toets.mjs` is daarin één stap (`package.json:18`) |
| Commentaar `toets.mjs:2`: draait op een wegwerpcluster (`initdb`, trust, een vrije poort) | De toets vraagt een database in het blijvende cluster op een vaste poort (`toets.mjs:11`, `toets.mjs:15`, `toetsdb.mjs:26`); `initdb` draait alleen als het cluster nog niet bestaat (`toetsdb.mjs:54`) |
| Commentaar `toets-slot.mjs:2-3`: `npm run toets` draait na het slot de keten (`toets:keten`) | Na het slot draait `toets-keten.mjs`, dat eerst `toets:bouw` en dan `toets:keten` doet (`package.json:16`, `toets-keten.mjs:12`) |
| `CLAUDE.md:16`, `docs/ARCHITECTURE.md:75`: de SQL-poort staat vooraan in de keten; `docs/handboek/moduleoverzicht.md:29`: eerste stap van de toetsketen | De SQL-poort is de eerste stap van `toets:keten` en de derde van de volle keten, na de bouwpoort en `uitrol-toets.mjs` (`package.json:17-18`, `toets-keten.mjs:12`). `CLAUDE.md:102` noemt de bouwpoort de eerste stap |
| `docs/handboek/moduleoverzicht.md:29`: de SQL-poort weigert SQL waarin een niet-constante `${}` staat | Alleen meer dan de nulmeting is rood; de invoegingen in `sql-poort.json` mogen blijven (`sql-poort.mjs:122`) |
| Commentaar `sql-poort.mjs:3`: leest elke `.query(` in de code | Alleen `.mjs`-bestanden; niet `sql-poort.mjs` zelf, geen pad met `toets` erin, niets onder `docs/` (`sql-poort.mjs:86-87`) |
| `docs/handboek/uitrollen.md:53`: 150 stappen (gemeten op 20 december 2026) | Op het meetpunt geeft de splitsing op `&&` 151 stappen: 2 uit `toets:bouw` en 149 uit `toets:keten` (`toets-keten.mjs:12`, `package.json:17-18`, eigen telling). Of de meting op een eerdere stand van dezelfde dag is gedaan, is `[onbekend]` |
| `docs/handboek/uitrollen.md:52`: `toets:keten` is de SQL-poort en ruim honderd toetsen | `toets:keten` bevat ook `npm audit --audit-level=critical` als tweede commando (`package.json:18`); `CLAUDE.md:20` noemt die stap wel |
| Commentaar `toetsdb.mjs:42-43`: het slot van het cluster gaat weg na meer dan 60 seconden en na 10 minuten hoe dan ook | De code telt pogingen (meer dan 120 en meer dan 1200), elk met 500 ms wachten en daarvoor een verbindingspoging van hooguit 2000 ms (`toetsdb.mjs:33`, `toetsdb.mjs:47-49`); de tijd kan dus langer zijn dan het commentaar zegt |
| Commentaar `toetsdb.mjs:3-4`: het cluster staat in `C:\dzt-uren-toetscluster` op poort 55433 | Dat zijn de beginwaarden; `UREN_TOETS_CLUSTER` en `UREN_TOETS_POORT` zetten een andere map en poort (`toetsdb.mjs:26-27`) |
| `docs/handboek/uitrollen.md:47` en `CLAUDE.md:102`: de bouwpoort keurt boven nummer 1659 een migratie zonder terugdraaiscript af | De regel staat zo in de code (`bouwpoort.mjs:29`, `bouwpoort.json:2`); op het meetpunt is het hoogste nummer 1650, dus er is nog geen migratie waarop hij is toegepast (eigen telling) |
| Commentaar `bouwpoort.mjs:5-6`: een nieuwe vaste datum is rood | Rood is een hoger aantal per bestand dan de nulmeting (`bouwpoort.mjs:77-78`); een datum erbij en een eraf in hetzelfde bestand geeft geen rood |

Niet als verschil gevonden in de gelezen secties: `--vanaf`, `--alleen`, `--hervat`, de eindregels groen en rood, het tijdenlog, de controle op Node, `klok-ok`, de waarschuwing binnen 14 dagen, `{ leeg: true }` en `UREN_TOETS_SJABLOON=uit` komen in `CLAUDE.md:98-105` en `docs/handboek/uitrollen.md:51-60` overeen met de code.
