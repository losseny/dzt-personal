# MLK-39 Plan in agenda

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een afspraakkaart zet de gebruiker met zijn klik één item in zijn eigen agenda, op de dag en tijd die hij kiest, zonder genodigden en meldingen. Daarna zet DZT geen automatisch potlood meer voor dit gesprek.
- **Stand in v1:** aan voor de route (`mail/routes.mjs:659`); vraagt de toestemming voor het potlood (calendar.events), anders 409 `geen_toestemming` (`mail/werklijst.mjs:289`). `[gecontroleerd]`.
- **Wie:** `editor` (`mail/werklijst.mjs:285-286`); de toestemming per gebruiker.
- **Schermen:** de werklijst, het planformulier bij een afspraak (`app.js:5706-5764`, `app.js:5738`); de knop Toestaan voor het potlood (`app.js:5792-5801`).
- **Routes, functie of taak:** `POST /api/v1/werkitems/:id/agenda` met `{ dag, van?, tot?, titel? }` (`mail/routes.mjs:659`); `planInAgenda` (`mail/werklijst.mjs:281-304`); `potlood.plan` (buiten deze module).
- **Regels:** een echte dag, tijden `uu:mm`, beide of geen, tot na van (`mail/werklijst.mjs:282-284`). Alleen soort `afspraak` (`mail/werklijst.mjs:288`). De titel zonder `Re:` en dergelijke, hooguit 200 tekens (`mail/werklijst.mjs:290-291`). De markering volgt uit item, dag en tijd, zodat een tweede klik geen tweede item maakt (`mail/werklijst.mjs:279`, `mail/werklijst.mjs:293`). De omschrijving zegt dat DZT niemand uitnodigt (`mail/werklijst.mjs:294`). Niet teruggelezen geeft 503 (`mail/werklijst.mjs:296`). De potloodactie van het gesprek gaat op `overgeslagen` met code `zelf_gepland` (`mail/werklijst.mjs:297-301`).
- **Gegevens:** schrijft `mail_actie`, `operations`; leest `mail_werkitem`, `mail_threads`, `app_users`.
- **Toets:** `mail/toets.mjs:2203`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `planInAgenda`, `lijktAfspraak`, `tijdUit` | `mail/werklijst.mjs:281`, `mail/werklijst.mjs:235`, `mail/werklijst.mjs:224` |
| `planFormulier` | `app.js:5719` |
