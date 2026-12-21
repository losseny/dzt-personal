# NOT-23 Todo zonder Ja

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een stap uit de dossierronde die iemand van DZT oppakt (een voornaam die de code herkent), staat meteen op Ja met die oppakker en de soort; hij gaat direct na de ronde naar Kleine to-do's of een projecttaak. Een stap voor de klant, een leverancier of niemand blijft een voorstel.
- **Stand in v1:** achter de vlag `notitie.autotodo` (beginwaarde `true`, `migraties/1053-dossier-oppakker.sql:8`); zonder vlag is de ruimte 0 en blijft elke stap een voorstel (`notitie-dossier.mjs:164-165`).
- **Wie:** de dossierronde, voor notities van de eigenaar.
- **Schermen:** de stappen op de klantkaart met wie en soort (`app.js:2364-2377`).
- **Routes, functie of taak:** binnen `verwerkInDossier` (`notitie-dossier.mjs:163-180`); daarna `dossierNaarNotion` vanuit de taak (`server.mjs:2331-2332`).
- **Regels:** hooguit `MAX_AUTOTODO` (10) per dag, geteld als stappen met bron `ai`, een oppakker, geen `besloten_op` en vandaag gemaakt in `Europe/Amsterdam`; daarboven weer een voorstel (`notitie-dossier.mjs:38`, `notitie-dossier.mjs:164-165`, `notitie-dossier.mjs:176-179`). Alleen een nieuwe regel telt (`notitie-dossier.mjs:179`). In de kaart kan een vanzelf-todo met bron `ai` nog Nee krijgen (`app.js:2381`).
- **Gegevens:** `dossier_item` (`oppakker`, `werksoort`, migratie `migraties/1053-dossier-oppakker.sql:4-5`).
- **Toets:** `toets.mjs:2465-2510` (blok met `team` en latere rondes).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `MAX_AUTOTODO`, `ruimte` in `verwerkInDossier` | `notitie-dossier.mjs:38`, `notitie-dossier.mjs:164` |
