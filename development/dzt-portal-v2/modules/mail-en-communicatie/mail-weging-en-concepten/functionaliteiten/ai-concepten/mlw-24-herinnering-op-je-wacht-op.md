# MLW-24 Een herinnering schrijven op Je wacht op

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in een gesprek waarin de gebruiker het laatst schreef, schrijft het model een korte herinnering op zijn eigen laatste bericht. Het wordt een concept dat meteen in Gmail komt; nooit verzonden.
- **Stand in v1:** aan (`mail/routes.mjs:680-686`). `[gecontroleerd]`.
- **Wie:** een `editor`-grant op de mailbox (`mail/concepten-ai.mjs:400`).
- **Schermen:** Command, werklijst en Je wacht op (`app.js:6065-6104`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/herinnering` (`mail/routes.mjs:681-686`) met `vraagConcept` soort `herinnering` en `voerConceptUit` op de achtergrond met de Gmail-koppeling (`mail/routes.mjs:682-684`); `schrijfHerinnering` (`mail/concepten-ai.mjs:396-427`); `herinneringPrompt` (`mail/concepten-ai.mjs:132-147`).
- **Regels:** het laatste bericht moet uitgaand zijn, anders `niet_wacht` (`mail/concepten-ai.mjs:405`); niet privé of reis (`mail/concepten-ai.mjs:406`); geen open concept (`mail/concepten-ai.mjs:407`); één tegelijk, binnen het dagbudget (`mail/concepten-ai.mjs:408-411`). De prompt: hooguit drie zinnen, alleen wat in zijn laatste bericht staat, niets verzinnen, geen groet (`mail/concepten-ai.mjs:138-143`). De keuring zoals een antwoordconcept, zonder momenten (`mail/concepten-ai.mjs:422`). Een antwoord op een eigen bericht gaat naar diens ontvangers (`mail/concepten.mjs:48`). De route antwoordt 202 met de stand (`mail/routes.mjs:685`).
- **Gegevens:** schrijft `mail_concept_opdracht`, `mail_weging_dag`, `mail_drafts`.
- **Toets:** `mail/toets.mjs:1635` (werklijst stap 4: de herinnering).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schrijfHerinnering`, `herinneringPrompt`, de route | `mail/concepten-ai.mjs:396`, `mail/concepten-ai.mjs:132`, `mail/routes.mjs:681` |
