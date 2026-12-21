# NOT-21 Een besluit op een dossierregel

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar kiest bij een stap of mail Ja, Nee, Later, Klaar of terug naar voorstel; bij een vraag vult hij een antwoord in of zet hem weer open; een afspraak of opmerking haalt hij weg. Bij een stap kiest hij wie het oppakt en de soort werk (support of project).
- **Stand in v1:** aan (`notities.mjs:223-250`).
- **Wie:** alleen de eigenaar met `notitie.schrijven` (`notities.mjs:224-225`). De route controleert niet of de notitie waar de regel uit komt privé of verwijderd is `[gecontroleerd]` (`notities.mjs:226`).
- **Schermen:** Command, in `klantDossierKaart` op de notitie en op de klantkaart (knoppen `app.js:2378-2382`, antwoord `app.js:2383-2391`, wie en soort `app.js:2364-2377`, alleen met `team`, dus op de klantkaart); portaal, in `dossierBlok` (`portaal/portaal.js:2363-2370`, `portaal/portaal.js:2388`), zonder keuze voor wie en soort.
- **Routes, functie of taak:** `POST /api/dossier/:id` (`notities.mjs:223-250`).
- **Regels:** een onbekende regel geeft 404; de rij wordt vergrendeld (`notities.mjs:226-227`). Stap met `oppakker` of `werksoort`: de oppakker moet de voornaam van een actief account op het eigen e-maildomein zijn; de soort is `support` of `project` (`notities.mjs:228-233`). Stap of mail: `besluit` is `ja`, `nee`, `later`, `klaar` of `voorstel`; zet `besloten_op` (`notities.mjs:234-236`). Nee haalt de projecttaken weg die uit deze regel kwamen, als ze op `todo` of `wacht` staan en nooit gewijzigd zijn (`row_version = 1`), met audit `projectstap.weg` (`notities.mjs:237-239`). Vraag: antwoord hooguit 1000 tekens; met antwoord `beantwoord`, leeg `open` (`notities.mjs:240-243`). Afspraak of opmerking: alleen `weg`, dat de stand `nee` geeft (`notities.mjs:244-246`). Audit `dossier.besluit` (`notities.mjs:248`). Klaar of Nee na een eerdere todo volgt in Kleine to-do's bij de uurronde (zie [NOT-26](not-26-stappen-naar-projecttaak-of-kleine-todos.md)). Offline gaat het verzoek in de wachtrij (`app.js:5098`).
- **Gegevens:** leest en schrijft `dossier_item`; leest `gebruiker`; schrijft `projectstap` via `weg` (`werk/projecttaken.mjs:106`); `audit_event`.
- **Toets:** `toets.mjs:2374` en verder.
- **Zekerheid:** `[gecontroleerd]`; `weg` in `werk/projecttaken.mjs` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/dossier/:id'` | `notities.mjs:223` |
| `besluit`, `wieSoort`, `stap` in `klantDossierKaart` | `app.js:2352`, `app.js:2365`, `app.js:2378` |
