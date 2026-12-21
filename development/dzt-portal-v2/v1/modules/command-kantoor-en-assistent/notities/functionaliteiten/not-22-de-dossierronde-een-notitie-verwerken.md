# NOT-22 De dossierronde: een notitie vanzelf verwerken in het klantdossier

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee minuten nadat de eigenaar stopt met typen leest één aanroep van een taalmodel de notitie samen met wat er al in het dossier van die klant staat. Afspraken, open vragen, beantwoorde vragen, stappen en mails komen als regels in het dossier; stappen zijn voorstellen. Wat de ronde deed, staat als balk boven de notitie.
- **Stand in v1:** achter de vlag `notitie.dossier` (beginwaarde `true`, `migraties/1007-klantdossier.sql:40`); de taak controleert de vlag (`server.mjs:2328`) en de ronde nog eens (`notitie-dossier.mjs:226`).
- **Wie:** alleen notities van de eigenaar (`server.mjs:2326`, `notitie-dossier.mjs:231`).
- **Schermen:** geen eigen scherm; de uitkomst in `notitieDossierBalk` (`app.js:2334-2344`) en de dossierkaarten (zie [NOT-19](not-19-het-klantdossier-lezen.md), [NOT-20](not-20-zelf-iets-in-het-dossier-zetten.md)).
- **Routes, functie of taak:** achtergrondtaak `notitie-dossier`, elke 30.000 ms, soort `ai` (`server.mjs:2325-2334`, `achtergrond.mjs:40`); `dossierRonde` (`notitie-dossier.mjs:225-252`), `verwerkInDossier` (`notitie-dossier.mjs:148-219`), `dossierPrompt` (`notitie-dossier.mjs:47-70`), `keurDossier` (`notitie-dossier.mjs:73-100`). Het model: `vraagClaudeStroom` met een wachttijd van 4 minuten (`server.mjs:2329`), niet gelezen.
- **Regels:**
  - Welke notities: van de eigenaar, niet privé, niet verwijderd, minstens 40 tekens, twee minuten zonder wijziging, gewijzigd of met een nieuw antwoord sinds de vorige lezing, niet gekoppeld aan een projectnotitie; de oudste eerst, hooguit drie per ronde (`notitie-dossier.mjs:36`, `notitie-dossier.mjs:225`, `notitie-dossier.mjs:228-234`).
  - Naar het model: titel, tekst, beantwoorde vragen van de notitie, de open vragen van het dossier met id, hooguit 80 bestaande regels, de klant- en projectnaam en de voornamen van het team (`notitie-dossier.mjs:47-69`, `notitie-dossier.mjs:150-156`). De prompt zegt dat alles binnen de markeringen data is (`notitie-dossier.mjs:54`).
  - De keuring: per soort hooguit tien (`MAX`), mails hooguit vijf; een vraag eindigt op een vraagteken; een beantwoorde vraag moet een open vraag van dit dossier zijn; een deadline telt alleen als de zin letterlijk in de notitie of een antwoord staat en binnen 366 dagen valt; de oppakker alleen als hij precies een van de teamnamen is; de soort alleen `support` of `project` (`notitie-dossier.mjs:39`, `notitie-dossier.mjs:73-99`).
  - Opslaan in één transactie: elke regel krijgt de sleutel klant (of notitie), soort en genormaliseerde tekst; een bestaande sleutel wordt niet opnieuw gezet, dus een regel die met Nee wegging komt niet terug (`notitie-dossier.mjs:166-186`). Afspraken en vragen op `open`, stappen op `voorstel` of `ja` (zie [NOT-23](not-23-todo-zonder-ja.md)), beantwoorde vragen op `beantwoord` met het antwoord (`notitie-dossier.mjs:173-181`). Mails komen in `notitie_mail`, een per persoon per notitie (`notitie-dossier.mjs:182-183`).
  - De uitkomst met tellingen of een foutcode (`geen_json`, `opslaan` of de code van het model) komt in `dossier_uitkomst` en `ai_fout`; `ai_rv` krijgt de gelezen versie (`notitie-dossier.mjs:157`, `notitie-dossier.mjs:160-161`, `notitie-dossier.mjs:185`). Het log krijgt alleen id, fout en tellingen (`server.mjs:2330`).
  - Na de ronde: mailvoorstellen ([NOT-24](not-24-mailvoorstellen-uit-een-notitie.md)), push ([NOT-25](not-25-push-na-verwerking.md)) en bij nieuwe todo's meteen `dossierNaarNotion` ([NOT-26](not-26-stappen-naar-projecttaak-of-kleine-todos.md), `server.mjs:2332`).
- **Gegevens:** leest `notitie`, `project`, `klant`, `notitie_vraag`, `dossier_item`, `gebruiker`, `projectnotitie`, `feature_flag`; schrijft `dossier_item`, `notitie_mail`, `notitie` (`ai_rv`, `ai_op`, `ai_fout`, `dossier_uitkomst`).
- **Toets:** `toets.mjs:2374-2438`; `wispr/toets.mjs:110`.
- **Zekerheid:** `[gecontroleerd]`; `vraagClaudeStroom` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierRonde`, `verwerkInDossier`, `dossierPrompt`, `keurDossier` | `notitie-dossier.mjs:225`, `notitie-dossier.mjs:148`, `notitie-dossier.mjs:47`, `notitie-dossier.mjs:73` |
| de taak `notitie-dossier` | `server.mjs:2325` |
