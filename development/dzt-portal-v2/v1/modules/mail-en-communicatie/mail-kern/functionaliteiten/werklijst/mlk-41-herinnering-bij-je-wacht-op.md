# MLK-41 Herinnering bij Je wacht op

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een gesprek waarin de gebruiker het laatst schreef, laat hij een herinnering schrijven: een AI-concept op zijn eigen laatste bericht, op de achtergrond, dat meteen als concept in Gmail komt. De werklijst toont per gesprek of de herinnering in Gmail staat.
- **Stand in v1:** aan voor de route (`mail/routes.mjs:681-686`). De opdracht en het concept horen bij de module mail-weging-en-concepten. `[gecontroleerd]` voor de facade.
- **Wie:** wie een grant heeft; zonder gesprek 404 (`mail/routes.mjs:683`).
- **Schermen:** de werklijst, Je wacht op (`app.js:6088-6117`, `app.js:6104`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/herinnering` (`mail/routes.mjs:681-686`); `metHerinnering` (`mail/werklijst.mjs:89-103`).
- **Regels:** antwoord 202 met de stand van de opdracht; is hij `bezig`, dan werkt de server hem los af en legt de uitkomst vast in Achtergrond (`mail/routes.mjs:684-685`, `mail/routes.mjs:27-30`). In de werklijst telt per gesprek de herinnering van de huidige versie; is die al verstuurd, dan kan er een nieuwe (`mail/werklijst.mjs:85-103`).
- **Gegevens:** schrijft `mail_concept_opdracht` (via `vraagConcept`); leest `mail_drafts`, `mail_threads`, `mailboxes`.
- **Toets:** `mail/toets.mjs:1699-1710`.
- **Zekerheid:** `[gecontroleerd]` voor de facade en `metHerinnering`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /threads/:id/herinnering'`, `opAchtergrond`, `metHerinnering` | `mail/routes.mjs:681`, `mail/routes.mjs:29`, `mail/werklijst.mjs:89` |
