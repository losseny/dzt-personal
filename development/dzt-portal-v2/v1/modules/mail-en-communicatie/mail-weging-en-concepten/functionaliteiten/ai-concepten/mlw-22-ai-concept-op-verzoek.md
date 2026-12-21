# MLW-22 AI-concept op verzoek

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker vraagt in een gesprek zelf om een AI-concept, met of zonder een eigen instructie. Het model schrijft; de gebruiker leest en past aan. Vanaf de knop gaat het niet vanzelf naar Gmail.
- **Stand in v1:** aan, zonder de flag `mail.concepten` (`mail/concepten-ai.mjs:367-371`, `mail/routes.mjs:715`). `[gecontroleerd]`.
- **Wie:** een `editor`-grant op de mailbox (`mail/concepten-ai.mjs:377`).
- **Schermen:** Command, knop AI-concept in een gesprek (`app.js:4115-4121`); het losse venster, Antwoord met AI (module mail-kern, MLK-47); het Kantoor via `mail.route` (`mail/routes.mjs:715`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/ai-draft` zonder `achtergrond` (`mail/routes.mjs:718-735`); via `vraagConcept` en `voerConceptUit` (MLW-23) naar `maakAiConcept` (`mail/concepten-ai.mjs:373-389`).
- **Regels:** alleen een gesprek met een inkomend bericht (`mail/concepten-ai.mjs:378-381`); nooit privé of reis (`mail/concepten-ai.mjs:382`, MLW-28); geen open concept in het gesprek, anders `al_concept` (`mail/concepten-ai.mjs:383`); één tegelijk per gesprek (`mail/concepten-ai.mjs:384`); binnen het dagbudget (`mail/concepten-ai.mjs:386`). Het model is Sonnet met 90 seconden, omdat Cloudflare na 100 seconden afbreekt (`mail/concepten-ai.mjs:372-373`). De instructie: platte tekst, hooguit 2000 tekens, alleen bij de knop (`mail/routes.mjs:722-723`); in de prompt binnen de regels en ook als bron voor de keuring (`mail/concepten-ai.mjs:90-91`, `mail/concepten-ai.mjs:296`). De knop geeft geen Gmail-koppeling mee (`mail/routes.mjs:724`). Uitkomsten: 201 met `draftId`, 409 `al_concept` of `bezig`, 200 `geen` met code, 404, 429 `budget_op`, anders 503 (`mail/routes.mjs:729-734`).
- **Gegevens:** zoals MLW-21; schrijft `mail_concept_opdracht` (MLW-23).
- **Toets:** `mail/toets.mjs:1160` (AI-concept op verzoek); `mail/toets.mjs:3888` (met instructie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakAiConcept`, de route `ai-draft` | `mail/concepten-ai.mjs:373`, `mail/routes.mjs:718` |
