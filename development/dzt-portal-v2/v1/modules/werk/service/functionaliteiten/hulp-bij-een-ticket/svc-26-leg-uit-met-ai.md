# SVC-26 Leg uit met AI

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klik van het team schrijft het model het probleem in gewoon Nederlands en een voorstel voor de oplossing. De uitleg staat naast het ticket; het ticket zelf verandert niet. Het voorstel wordt pas de beoogde oplossing op Neem over (SVC-12).
- **Stand in v1:** achter `werk` en `werk.schrijver` (`werk/routes.mjs:512`). `[gecontroleerd]`.
- **Wie:** wie het item mag zien en Service mag schrijven; de knop alleen op een open ticket (`werk/scherm.js:1140`).
- **Schermen:** Leg uit met AI in In het kort (`werk/scherm.js:1139-1153`).
- **Routes, functie of taak:** `POST /api/werk/:id/uitleg` (`werk/routes.mjs:511-541`); `werk/uitleg.mjs`; het model is de CLI zonder gereedschap, model `sonnet`, 90 seconden (`werk/routes.mjs:113-114`).
- **Regels:** een advisory lock per ticket (`werk/routes.mjs:513`). Niet op een gesloten ticket (409, `werk/routes.mjs:515`). Hooguit `UITLEG_PER_DAG` = 10 keer per ticket per dag; een mislukte poging telt ook (429, `werk/uitleg.mjs:9`, `werk/routes.mjs:516-518`). Naar het model alleen titel (300), omschrijving (2000), de laatste vijf meldingen van het apparaat en soort en model (`werk/uitleg.mjs:16-20`, `werk/routes.mjs:522-528`). Klant, integrator en eindklanten worden gemaskeerd; een regel die daarna nog een naam noemt, valt weg (`werk/routes.mjs:529`, `werk/aanvulling.mjs:38-56`). IP- en MAC-adressen gaan eruit (`werk/uitleg.mjs:15-17`). Het antwoord moet JSON met twee teksten zijn; een antwoord dat de klant noemt, valt af (`werk/uitleg.mjs:40-51`). Eén uitleg per ticket, de laatste wint (`werk/routes.mjs:537-538`). Audit `werkitem.uitleg` met alleen een code (`werk/routes.mjs:534`, `werk/routes.mjs:539`).
- **Gegevens:** schrijft `werk_uitleg`, `audit_event`; leest `werkitem`, `klant`, `apparaat`, `apparaat_melding`, `projectdoc`.
- **Toets:** geen eigen toets gevonden in de gelezen kopregels `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/uitleg'` | `werk/routes.mjs:511` |
| `uitlegInvoer`, `uitlegPrompt`, `keurUitleg` | `werk/uitleg.mjs:16`, `werk/uitleg.mjs:22`, `werk/uitleg.mjs:40` |
| `verbodenVan`, `maskeer` | `werk/aanvulling.mjs:38`, `werk/aanvulling.mjs:51` |
