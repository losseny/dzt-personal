# MLW-44 Concepten en het opstelscherm in Command

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Command de stapel `#concepten` (voorstellen bovenaan, daaronder de Gmail-concepten als kaarten met Pas aan, Open in Gmail, Verberg, Verstuur en Verwijder, het blok Verwijderd en wat alleen in DZT staat) en het opstelscherm `#concept/<id>` (ontvangers, onderwerp, tekst met automatisch opslaan, handtekening, Zet in Gmail, Weggooien).
- **Stand in v1:** doorgestuurd. Op het portaal gaan `#concepten` en `#concept` naar `/#concepten` van het portaal (`app.js:113-119`, `app.js:389-390`); op `app.dztechnologies.dev` gaat de eigenaar mee naar het portaal en een ander blijft, omdat Concepten op het portaal alleen van de eigenaar is (`app.js:124-140`). `#concept/<id>` stuurt zelf door naar de kaart in de stapel als het concept in Gmail staat (`app.js:4446-4451`). `[gecontroleerd]`.
- **Wie:** het menu toont Concepten voor de eigenaar of wie `mail.gebruiken` heeft (`app.js:341`, `app.js:532`).
- **Schermen:** `toonStapel` (`app.js:4627`), `toonConcept` (`app.js:4446-4577`), `conceptenRij` (`app.js:5049-5053`); foutteksten `STAPEL_FOUT` (`app.js:4592`).
- **Routes, functie of taak:** `GET /api/v1/concepten` (`app.js:4658`, `app.js:4671`), `POST /api/v1/concepten/verberg|toon|herschrijf|bewaar` (`app.js:4823`, `app.js:4831`, `app.js:4987`, `app.js:5009`), `POST /api/v1/concepten/:id/verstuur|verwijder|herstel` (`app.js:4953`, `app.js:4897`, `app.js:4677`), `GET|POST|PATCH /api/v1/drafts` (`app.js:4442`, `app.js:4454`, `app.js:4485`, `app.js:5034`), `POST /api/v1/drafts/:id/gmail|discard|signature` (`app.js:4564`, `app.js:4573`, `app.js:4543`, `app.js:4794`, `app.js:4808`).
- **Regels:** Verstuur en Verwijder vragen een bevestiging en tellen 10 seconden af met Ongedaan; Ongedaan stuurt niets naar de server (commentaar `app.js:4587`). Verversen elke minuut tekent alleen wat nieuw is (`app.js:4588`).
- **Gegevens:** via de routes.
- **Toets:** geen toets van het scherm in een browser gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de regels die hier genoemd zijn; het scherm is niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonStapel`, `toonConcept`, `portaalPlek`, `doelOpPortaal` | `app.js:4627`, `app.js:4446`, `app.js:117`, `app.js:129` |
