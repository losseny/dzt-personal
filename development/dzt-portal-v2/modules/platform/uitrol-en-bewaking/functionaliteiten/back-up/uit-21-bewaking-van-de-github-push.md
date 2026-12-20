# UIT-21 Bewaking van de GitHub-push

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak kijkt elk uur of de lokale tak `module-1-uren` al meer dan een dag voorloopt op `origin/module-1-uren`. Zo ja, dan is de taak rood met de code `github_achter`. De taak pusht zelf niet.
- **Stand in v1:** aan in productie; in het blok dat niet draait als `UREN_PG` gezet is (`server.mjs:2262`, `server.mjs:2409`).
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; de taak staat in Instellingen › Achtergrond (UIT-20).
- **Routes, functie of taak:** geen route; de taak `github` met interval `3600e3` (`server.mjs:2409`); `githubAchter` en `ongepushtSinds` (`backup.mjs:269-281`).
- **Regels:**
  - De taak leest alleen de lokale git-gegevens; geen netwerk (`server.mjs:2407-2408`, `backup.mjs:276-278`).
  - "Sinds wanneer" komt uit de reflog van de tak (wanneer de tak die commit kreeg), niet uit de committijd (`backup.mjs:266-273`).
  - Alles gepusht geeft `ok`. Loopt de tak voor maar weet de reflog niet sinds wanneer, dan telt het als oud (`backup.mjs:268`, `backup.mjs:270-272`).
  - De grens is 24 uur (`backup.mjs:280`).
  - De push zelf is volgens het commentaar een Windows-taak "GitHub Push" met een script buiten de repo (`backup.mjs:265`) `[alleen documentatie]`.
- **Gegevens:** geen tabellen; de git-repo.
- **Toets:** `backup.mjs:368-373` (`ongepushtSinds`).
- **Zekerheid:** `[gecontroleerd]` voor de taak; de Windows-taak die pusht staat niet in de repo.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De taak `github` | `server.mjs:2409` |
| `githubAchter`, `ongepushtSinds` | `backup.mjs:275`, `backup.mjs:269` |
