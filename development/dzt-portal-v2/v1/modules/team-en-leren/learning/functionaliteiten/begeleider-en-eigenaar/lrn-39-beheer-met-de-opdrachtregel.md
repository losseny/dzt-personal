# LRN-39 Beheer met de opdrachtregel

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server zet de beheerder met `npm run learning -- <opdracht>` de flag `learning` en de herinnering, maakt een profiel (route, begeleider, startdatum), zet stage of lerende en de urenkeurder; ook start hij de batch, de filmpjes, de vijf vragen of een voorbeeld zonder opslaan. Een profiel maken kan alleen zo; er is geen scherm voor.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** wie op de server de opdrachtregel heeft; schrijft als de eigenaar (`scripts/learning.mjs:22`, het e-mailadres staat hard in de code, niet overgenomen).
- **Schermen:** geen scherm. De lege staat van het overzicht verwijst naar `npm run learning -- profiel` (`learning.js:685`).
- **Routes, functie of taak:** `scripts/learning.mjs` (`package.json:88`); opdrachten `stand|aan|uit` (`scripts/learning.mjs:25-30`), `push` (`scripts/learning.mjs:31-42`), `profiel` (`scripts/learning.mjs:43-54`), `keurder` (`scripts/learning.mjs:55-65`), `stage` (`scripts/learning.mjs:66-77`), `batch`, `videos`, `vragen`, `voorbeeld` (`scripts/learning.mjs:78-108`).
- **Regels:**
  - `profiel` neemt alleen `it`, `dev` of `lead` aan (`scripts/learning.mjs:43`), terwijl de uitleg bovenaan ook `basis` noemt (`scripts/learning.mjs:4`).
  - Het account moet al bestaan (Beheer); het agent-account krijgt geen profiel (`scripts/learning.mjs:49-50`).
  - Het systeem maakt nergens accounts aan en zet geen wachtwoorden (`scripts/learning.mjs:17`).
  - `voorbeeld` schrijft markdown naar een pad en slaat niets op; met `LEARNING_RUW` ook de ruwe uitvoer per poging (`scripts/learning.mjs:115-147`, `learning/stof.mjs:230`).
- **Gegevens:** schrijft `feature_flag`, `learning.profiel`, `learning.stuk`.
- **Toets:** geen toets van het script gevonden; `learning/toets.mjs:221` zet profielen zoals de opdrachtregel.
- **Zekerheid:** `[gecontroleerd]`. Het bestand staat in `scripts/` en hoort volgens de indeling bij Uitrol en bewaking.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdrachten | `scripts/learning.mjs:25` tot `scripts/learning.mjs:112` |
| `voorbeeld` | `scripts/learning.mjs:115` |
