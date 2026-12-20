# PRF-12 Het doel van de week zetten en afvinken

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een medewerker heeft per week een doel in een zin. Hij zet het zelf, of zijn begeleider of de eigenaar zet het voor hem; alleen hijzelf vinkt het af.
- **Stand in v1:** de route is aan, zonder flag (`team/jedag.mjs:223-245`). Beide schermen staan in Command en zijn op het portaal doorgestuurd (PRF-13, PRF-14). `[gecontroleerd]`.
- **Wie:** iedere ingelogde gebruiker behalve de agent voor zijn eigen doel; voor een ander alleen wie hem volgens `learning.zicht` mag zien (`team/jedag.mjs:231`). Nooit een doel voor de agent of de eigenaar (`team/jedag.mjs:228-230`); de eigenaar kan `doelAf` niet gebruiken (`team/jedag.mjs:240`).
- **Schermen:** Command, `#jedag`: het blok Doel van de week (`app.js:1350-1361`). Command, `#team/<id>`: de knop + Doel of Doel aanpassen (`app.js:1546-1548`).
- **Routes, functie of taak:** `POST /api/jedag` met `{ doel: { tekst, voor } }` (`team/jedag.mjs:223-238`) of `{ doelAf: true|false }` (`team/jedag.mjs:239-245`); lezen via `GET /api/jedag`, het veld `doel` (`doelVan`, `team/jedag.mjs:97`).
- **Regels:** Tekst 1 tot 300 tekens; `voor` is een geheel getal en is zonder opgave de aanvrager (`team/jedag.mjs:224-227`). Het doel hoort bij de maandag van de lopende week (`team/jedag.mjs:222`). Eén doel per persoon per week: een nieuw doel overschrijft het oude zolang dat niet af is; is het af, dan 409 (`team/jedag.mjs:232-235`). Audit `doel.gezet` met voor wie (`team/jedag.mjs:236`). `doelAf` zet of wist `af_op` op het eigen doel van deze week; 409 als er geen open doel is of het doel niet af is (`team/jedag.mjs:242-243`). De database heeft daarnaast eigen regels per rij (`migraties/1015-nieuws-doel.sql:39-45`).
- **Gegevens:** leest en schrijft `learning.doel`; schrijft `audit_event`; leest `gebruiker`.
- **Toets:** `learning/toets.mjs:1145-1174`.
- **Zekerheid:** `[gecontroleerd]`; de functie `learning.zicht` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de takken `doel` en `doelAf` | `team/jedag.mjs:223`, `team/jedag.mjs:239` |
| `doelVan` | `team/jedag.mjs:97` |
| het blok op `#jedag` en de knop op `#team/<id>` | `app.js:1350`, `app.js:1546` |
