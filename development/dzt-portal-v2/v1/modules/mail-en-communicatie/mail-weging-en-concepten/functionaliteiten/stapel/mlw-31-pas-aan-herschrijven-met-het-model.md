# MLW-31 Pas aan: een concept laten herschrijven

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker typt of spreekt een wens ("korter", "noem de levertijd"); het model herschrijft het concept of voorstel en de gebruiker ziet het verschil. Er wordt niets geschreven tot hij Bewaar kiest (MLW-32 of MLW-16).
- **Stand in v1:** aan (`mail/routes.mjs:824-830`). `[gecontroleerd]`.
- **Wie:** iedereen die de stapel ziet, met een Gmail-koppeling voor een Gmail-concept (`mail/stapel.mjs:186-188`) of een `editor`-grant voor een voorstel (`mail/stapel.mjs:263-266`).
- **Schermen:** Command, Pas aan in de stapel (`app.js:4987`); het portaal, Aanpassen (`portaal/portaal.js:2042`, `portaal/portaal.js:2101`).
- **Routes, functie of taak:** `POST /api/v1/concepten/herschrijf` (`mail/routes.mjs:824-830`); `herschrijf` (`mail/stapel.mjs:222-253`), `herschrijfPrompt` (`mail/stapel.mjs:201-215`), `vers` (`mail/stapel.mjs:186-198`), `voorstelVers` (`mail/stapel.mjs:263-270`).
- **Regels:** wens verplicht, hooguit 500 tekens (`mail/stapel.mjs:223-224`). Een Gmail-concept wordt vers gelezen en moet nog hetzelfde bericht zijn, anders `gewijzigd` of `weg` (`mail/stapel.mjs:186-198`); een voorstel moet nog dezelfde revisie hebben (`mail/stapel.mjs:263-270`). Nooit privé of reis naar het model, ook niet het laatste inkomende bericht (`mail/stapel.mjs:228-235`). Het dagbudget in één statement (`mail/stapel.mjs:237-239`); een limiet, login of ontbrekende CLI geeft de plek terug (`mail/stapel.mjs:243-246`). Sonnet met 90 seconden (`mail/stapel.mjs:222`). Dezelfde keuring als een AI-concept; de wens telt als bron (`mail/stapel.mjs:248-251`). Foutcodes worden statussen (`mail/routes.mjs:827`).
- **Gegevens:** schrijft alleen `mail_weging_dag.concepten`; leest `mail_drafts`, `mail_threads`, `mail_messages`, `app_users`.
- **Toets:** `mail/toets.mjs:3220`; `voorstel-toets.mjs:125`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herschrijf`, `herschrijfPrompt`, `vers`, `voorstelVers` | `mail/stapel.mjs:222`, `mail/stapel.mjs:201`, `mail/stapel.mjs:186`, `mail/stapel.mjs:263` |
