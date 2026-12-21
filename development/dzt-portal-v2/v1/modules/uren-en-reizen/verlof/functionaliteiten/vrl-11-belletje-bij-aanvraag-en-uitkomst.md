# VRL-11 Belletje bij een aanvraag en bij de uitkomst

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een nieuwe aanvraag krijgt de eigenaar een regel in zijn inbox (het belletje); bij goedkeuren of afwijzen krijgt de aanvrager er een. Een tik opent Verlof in de Uren-app.
- **Stand in v1:** flag `verlof` (true); geen eigen vlag.
- **Wie:** ontvanger is de eigenaar (aanvraag) of de aanvrager (uitkomst).
- **Schermen:** geen eigen scherm; het belletje heeft app `uren` en pad `#verlof` (`verlof/routes.mjs:168`), het label `Verlof` in `inbox/inbox.js:19`; de Uren-app opent dan Verlof (`urenapp/urenapp.js:1682-1683`).
- **Routes, functie of taak:** de functie `meld` (`verlof/routes.mjs:167-169`), aangeroepen in `POST /api/verlof` (`verlof/routes.mjs:216`) en `POST /api/verlof/:id` (`verlof/routes.mjs:238`); de tekst uit `omschrijving` (`verlof/routes.mjs:128-133`).
- **Regels:** bij een aanvraag alleen als de aanvrager niet de eigenaar is; titel "Verlof aangevraagd: <naam>, <omschrijving>", sleutel `verlof:<id>` (`verlof/routes.mjs:216`). Bij de uitkomst alleen bij goedkeuren of afwijzen en als de aanvrager niet de beslisser is; titel "Je verlof is <stand>: <omschrijving>", sleutel `verlofuit:<id>` (`verlof/routes.mjs:238`). Nooit de notitie (`verlof/routes.mjs:10`, `verlof/routes.mjs:127-133`). De ontvanger wordt gezocht op e-mail, actief en geen agent; titel hooguit 300 tekens, sleutel hooguit 80; een tweede regel met dezelfde sleutel wordt niet geschreven (`verlof/routes.mjs:167-169`). De inbox-soort `verlof` is in de migratie toegevoegd (`migraties/1550-verlof.sql:43-51`). Er gaat geen mail of push uit vanuit deze module `[gecontroleerd]` (`verlof/routes.mjs:2-3`, geen andere uitgang in `verlof/routes.mjs`).
- **Gegevens:** schrijft `inbox`; leest `gebruiker`.
- **Toets:** `verlof/toets.mjs:111-115` (belletje voor de eigenaar zonder notitie); `verlof/toets.mjs:128-129` (de uitkomst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meld`, `omschrijving` | `verlof/routes.mjs:167`, `verlof/routes.mjs:128` |
| Inbox-soort | `migraties/1550-verlof.sql:44-51` |
