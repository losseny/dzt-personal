# LRN-01 Toegang tot Learning

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie Learning binnenkomt, op welk adres en als wie. Elke route van het leerdeel gaat eerst door de poort, die bepaalt of iemand eigenaar, deelnemer met een profiel, begeleider, deelnemer of beoordelaar van een losse opdracht of stagiair met stageopdrachten is. Wie geen van die rollen heeft, krijgt 404.
- **Stand in v1:** achter de flag `learning` (beginwaarde `false`, `migraties/961-learning.sql:188-189`). Uit = elke route van het leerdeel en de kennisbank geeft 404 (`learning/routes.mjs:90`, `learning/kennis.mjs:357`, `learning/kennis-aanpassen.mjs:141`, `server.mjs:1033`). De stand in productie is `[onbekend]`.
- **Wie:** de eigenaar (`isFitEigenaar`: recht `cc.eigenaar` en het e-mailadres van de eigenaar, `fit/routes.mjs:17`); iemand met een rij in `learning.profiel`; een begeleider (`begeleider_id`); een deelnemer of beoordelaar van een losse opdracht (op e-mail in de code); de deelnemer van een stage (op e-mail in de code). Het agent-account telt in de poort als eigenaar (`learning/routes.mjs:91`), maar de server laat het alleen `GET /api/learningstatus` doen (`server.mjs:385`).
- **Schermen:** `learning.dztechnologies.dev` (eigen adres, `/` is de schil van Learning, `server.mjs:1579-1582`); `/learning` op `portal.dztechnologies.dev` (`server.mjs:268`, `server.mjs:276-277`); `/learning` op `app.dztechnologies.dev` (`server.mjs:1211`).
- **Routes, functie of taak:** `poort(ik)` (`learning/routes.mjs:89-102`); de hostregels `LEARNING`, `LEARNING_PAD`, `LEARNING_SCHIL` (`server.mjs:231-235`); `stagiairMag` (`server.mjs:337`); de identiteit op het eigen adres (`server.mjs:410-428`).
- **Regels:**
  - Op `learning.dztechnologies.dev` bestaan alleen de paden in `LEARNING_PAD` en `LEARNING_SCHIL`; de rest geeft 404 (`server.mjs:1333`, `server.mjs:1581`). In `LEARNING_PAD` staan ook `/api/leren` (de CEO-route), `/api/inbox` en `/api/releases` (`server.mjs:233`).
  - Op dat adres telt alleen een JWT van de eigen Access-app (`config.learning_aud`); geen Google-login (`server.mjs:427-428`, `server.mjs:1486`). Zonder `learning_aud` is de identiteit onbereikbaar (`server.mjs:428`).
  - De rol `stagiair` op `app.dztechnologies.dev` mag alleen `LEARNING_PAD`, `LEARNING_SCHIL` (GET), de statische bestanden en `STAGIAIR_ROUTES` (`server.mjs:337`, `server.mjs:1589`).
  - Op het portaal staan de paden van Learning in `portaalMag` (`server.mjs:276-277`).
  - Elke leesactie loopt in een transactie met `learning.ik` en `learning.eigenaar` gezet, zodat de RLS van het schema `learning` nog een keer filtert (`learning/stof.mjs:334-341`, `learning/routes.mjs:30`, `migraties/961-learning.sql:24-25`).
- **Gegevens:** leest `learning.profiel`; `gebruiker`.
- **Toets:** `learning/toets.mjs:205` (uit), `learning/toets.mjs:227` (toegang), `learning/toets.mjs:234` (de stagiair), `learning/toets.mjs:872` (de host-schil), `learning/toets.mjs:1202` (weer uit).
- **Zekerheid:** `[gecontroleerd]`. Welke e-mailadressen op de lijst van de Access-app staan, ligt buiten de code `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poort`, `lees`, `zet` | `learning/routes.mjs:89`, `learning/routes.mjs:103`, `learning/routes.mjs:30` |
| `inLearning` | `learning/stof.mjs:334` |
| `LEARNING`, `LEARNING_PAD`, `LEARNING_SCHIL` | `server.mjs:231`, `server.mjs:233`, `server.mjs:235` |
| `stagiairMag`, `maakWie` (learningCheck) | `server.mjs:337`, `server.mjs:412` |
| `learning.ik()`, `learning.eigenaar()`, `learning.zicht()` | `migraties/961-learning.sql:24`, `migraties/961-learning.sql:25`, `migraties/961-learning.sql:39` |
