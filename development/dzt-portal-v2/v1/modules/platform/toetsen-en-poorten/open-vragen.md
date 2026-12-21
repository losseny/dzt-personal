# Toetsen en poorten: open vragen en niet onderzocht

**Module:** [Toetsen en poorten](toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Op welke computers draait de keten? Alleen op de computer van productie, of ook elders (zie [knelpunten](knelpunten.md), punt 1)?
- Wie mag een nulmeting vastleggen (`--vastleggen`) en hoe wordt dat nagekeken?
- Waarom staat `terug_vanaf` op 1659 terwijl het hoogste migratienummer 1650 is? Is dat het eerstvolgende nummer na een afspraak?
- Horen de tien toetsbestanden die niet als stap in de keten staan er bewust buiten ([TPO-23](functionaliteiten/tpo-23-een-toets-los-draaien.md))?
- Waar staat de lijst met verbeterpunten (24, 25, 46, 47) waar de code naar verwijst?
- Is het de bedoeling dat de 204 invoegingen in `sql-poort.json` en de 3815 datums in `bouwpoort.json` worden afgebouwd?

Buiten de code:

- De stand op de computer van productie: of het toetscluster bestaat en draait, welke databases erin staan, de inhoud van `logs/toets-tijden.jsonl` en van `log.txt` van het cluster.
- Of de keten op het meetpunt groen is. Er is niets uitgevoerd.
- Hoe lang de keten duurt; `docs/handboek/uitrollen.md:53` noemt een meting van 20 december 2026 `[alleen documentatie]`.
- Het plan `plannen/sql-injectie-27nov.md` waar `sql-poort.mjs:1` naar verwijst; het staat niet in de repo.
- Het gedrag van `npm audit` (bron van de gegevens, gedrag zonder netwerk).

Niet onderzocht:

- De inhoud van de blokken van `toets.mjs` na regel 262 (alleen de kopregels) en wat elke bewering zegt.
- De andere toetsbestanden van de keten en of ze elkaar aanroepen.
- `uitrol-toets.mjs`, `uitrol.mjs`, `herstelproef.mjs` en `scripts/proef.mjs` (andere modules).
- Of de telling van de poorten op het meetpunt gelijk is aan de nulmetingen (daarvoor moeten de poorten draaien).
- `sql-poort.json` is niet regel voor regel gelezen (regels 1-80 en een steekproef); het totaal komt uit een telling.
