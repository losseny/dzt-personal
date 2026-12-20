# Uitrol en bewaking: toetsen

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `uitrol-toets.mjs` | ja, in `toets:bouw` (`package.json:17`) | De controle op de echte map (`:18`) en op een wegwerpmap met elke soort fout (`:23`); de laatste goede commit (`:46`); terugrollen op een wegwerprepo (`:58`); alleen terug, nooit opzij (`:84`). Geen herstart (`:2`) |
| `productieslot-toets.mjs` | ja, in `toets:keten` (`package.json:18`); los met `npm run toets:productieslot` (`package.json:19`) | Schrijfwijzen van de productiemap (`:10`); productie mag (`:15`); worktree met en zonder `UREN_PG` (`:18`); `DZT_AGENT=codex` (`:22`); het slot staat in de brontekst voor het gevaarlijke deel van `herstart.mjs`, `setup.mjs`, `backup.mjs` en `server.mjs` (`:29-35`); echt starten met `DZT_AGENT=codex` weigert (`:37`) |
| `backup.mjs --toets` | ja, in `toets:keten` (`package.json:18`) | De vaste momenten met zomertijd en wintertijd (`backup.mjs:303-315`); een mislukte poging en een mislukte Drive-kopie (`:316-325`); de wissel met een open bestand (`:326-340`); snoeien (`:341-343`); versleutelen en ontsleutelen, ook in stukken (`:344-367`); `ongepushtSinds` (`:368-373`) |
| `wachter-toets.mjs` | nee (niet in `package.json`; zie `inventaris/toetsen.md`) | De pure delen: soort (`:9`), tasklist (`:16`), stand en mail overdag en in de nacht (`:20-38`), structureel (`:45`), de mailtekst (`:53`), sluiten (`:58`), de AI-login (`:72`), de signalen (`:84`) |
| `toets.mjs` (deel) | ja | `GET /api/health` zonder identiteit en zonder gegevens (`toets.mjs:227-228`); FUND-09: een back-up met een nep-Drive, het codepakket, een Drive-fout, de herstelproef en de lichte factuurback-up (`toets.mjs:1511-1569`) |
| `fit/toets.mjs`, `groei/toets.mjs`, `locatie/toets.mjs` (deel) | horen bij andere modules | Roepen `maakBackup` aan; `locatie/toets.mjs:386` ook `herstel` |

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels:

- het stoppen en starten in `herstart.mjs` en de herstart in `uitrol.mjs` (`uitrol-toets.mjs:2`);
- de ronde van de wachter met echte taken, processen en mail (`wachter-toets.mjs:1`) en de opdrachten `stand`, `mail`, `sluiten`, `proefmail`;
- `setup.mjs` voorbij het slot;
- de opdracht `terugmigratie` in `uitrol.mjs`;
- het serverlog en het vastleggen van de laatste goede commit vanuit `herstart.mjs`;
- `scripts/taak-uren.ps1`, `scripts/opruimen.mjs`, `scripts/ai-meting.mjs`, `scripts/proef.mjs`;
- alles in `voordeur/`, de luisteraar van de voordeur in `server.mjs` en de workflow;
- `githubAchter` met een echte repo (alleen `ongepushtSinds` is getoetst).

De toetsbestanden zijn op de koppen van hun blokken gelezen, niet op elke bewering.
