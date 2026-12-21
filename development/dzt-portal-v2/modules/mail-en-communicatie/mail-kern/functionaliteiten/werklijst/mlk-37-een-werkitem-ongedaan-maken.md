# MLK-37 Een werkitem ongedaan maken

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een afgehandeld werkitem gaat terug naar open; een zelf ingedeeld item zonder actie verdwijnt. Een verstuurd antwoord kan niet terug.
- **Stand in v1:** aan (`mail/routes.mjs:689`). `[gecontroleerd]`.
- **Wie:** `editor` (`mail/werklijst.mjs:624-625`).
- **Schermen:** de melding met Ongedaan na een actie of indelen (`app.js:5537`, `app.js:5587`, `app.js:5420-5449`).
- **Routes, functie of taak:** `POST /api/v1/werkitems/:id/ongedaan` (`mail/routes.mjs:689`); `werkitemOngedaan` (`mail/werklijst.mjs:623-675`).
- **Regels:** een open item met bron `mens` wordt verwijderd; zijn indeelklik wordt teruggedraaid met een correctie `ongedaan`, alleen als dat de laatste klik was en er geen ander eigen item open staat (`mail/werklijst.mjs:627-645`). Verstuurd geeft 409 `cannot_undo` (`mail/werklijst.mjs:647`). Een todo die nog niet geschreven is, wordt niet meer gepland; is hij al gemaakt, dan gaat hij via `maakOngedaan` op Archived; is de worker bezig, dan 409 `todo_bezig` (`mail/werklijst.mjs:648-660`). Een notitie verdwijnt alleen als hij sinds het bewaren niet is aangepast, anders 409 `al_aangepast` (`mail/werklijst.mjs:661-667`). Het item gaat terug naar open en Klaar wordt gewist; een Gmail-concept blijft staan (`mail/werklijst.mjs:668-673`).
- **Gegevens:** schrijft `mail_werkitem`, `mail_bak_correcties`, `mail_bak`, `mail_actie`, `notitie`.
- **Toets:** `mail/toets.mjs:866-884`.
- **Zekerheid:** `[gecontroleerd]`. `maakOngedaan` staat in `mail/notion-todo.mjs` en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkitemOngedaan` | `mail/werklijst.mjs:623` |
