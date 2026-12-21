# MLW-37 Herstel: een verwijderd concept terugzetten

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** binnen dertig dagen zet de eigenaar een verwijderd concept terug in Gmail, in hetzelfde gesprek. Daarna wordt de kopie gewist.
- **Stand in v1:** aan (`mail/routes.mjs:554-562`). `[gecontroleerd]`.
- **Wie:** dezelfde sloten als Verwijder (`mail/verwijder.mjs:130-131`, `mail/verwijder.mjs:139-140`).
- **Schermen:** Command, het blok Verwijderd (N) onder de stapel (`app.js:4674-4677`); het portaal (`portaal/portaal.js:2120`).
- **Routes, functie of taak:** `POST /api/v1/concepten/:id/herstel` (`mail/routes.mjs:554-562`); `herstel` (`mail/verwijder.mjs:129-171`); de lijst `verwijderdLijst` (`mail/verwijder.mjs:174-183`).
- **Regels:** alleen een concept met stand `verwijderd` (`mail/verwijder.mjs:133-135`); dezelfde sleutel geeft het eerste antwoord, een tweede herstel `al_hersteld` (`mail/verwijder.mjs:136-137`); na `wis_na` of zonder kopie `verlopen` (`mail/verwijder.mjs:138`). Eerst ontsleutelen, dan claimen, zodat een onleesbare kopie de rij niet op bezig laat staan (`mail/verwijder.mjs:141-147`). Eén `drafts.create` met de ruwe MIME en het gesprek; zegt Google zeker nee, dan mag het later opnieuw (`mail/verwijder.mjs:149-157`). Teruglezen: bestaat het nieuwe concept niet, dan `onbekend`; anders `hersteld` met `gelijk` als het gesprek hetzelfde is en de kopie gewist (`mail/verwijder.mjs:158-170`). De lijst: hooguit 50, nieuwste eerst, aan en onderwerp ontsleuteld (`mail/verwijder.mjs:174-183`). Het commentaar noemt een grens van Google rond 5 MB voor deze aanroep (`mail/verwijder.mjs:61`).
- **Gegevens:** schrijft `mail_concept_verwijderd` (`herstel`, `herstel_sleutel`, `nieuw_draft_id`, `hersteld_op`).
- **Toets:** `mail/toets.mjs:3340-3412`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herstel`, `verwijderdLijst` | `mail/verwijder.mjs:129`, `mail/verwijder.mjs:174` |
