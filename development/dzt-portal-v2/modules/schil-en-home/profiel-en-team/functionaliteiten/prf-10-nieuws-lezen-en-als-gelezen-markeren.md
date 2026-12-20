# PRF-10 Nieuws lezen en als gelezen markeren

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** iedereen ziet de laatste vijf nieuwsberichten voor zijn rol, met een markering voor wat hij nog niet las. Openen telt als gelezen.
- **Stand in v1:** aan; geen flag (`team/jedag.mjs:92-96`, `team/jedag.mjs:200-205`). `[gecontroleerd]`.
- **Wie:** iedere ingelogde gebruiker behalve de agent (`team/jedag.mjs:130`); ook de eigenaar (`team/jedag.mjs:185-186`).
- **Schermen:** het portaal, Home: het paneel Nieuws (`portaal/portaal.js:463-464`, `nieuwsRegel` `portaal/portaal.js:1136-1149`). Command, `#jedag`: het blok Nieuws (`app.js:1363-1371`), doorgestuurd op het portaal (PRF-14).
- **Routes, functie of taak:** `GET /api/jedag`, het veld `nieuws` (`nieuwsVoor`, `team/jedag.mjs:92-96`); `POST /api/jedag` met `{ gelezen: <id> }` (`team/jedag.mjs:200-205`).
- **Regels:** Een bericht is voor iemand als `rollen` leeg is of zijn rol bevat; de laatste vijf op datum (`team/jedag.mjs:95`). `gelezen` moet een positief geheel getal zijn en het bericht moet in zijn vijf staan, anders 404 (`team/jedag.mjs:201-202`). Dubbel markeren doet niets (`team/jedag.mjs:203`). Op Home klapt een bericht open met tekst en link; als link gelden alleen een eigen pad, `#` of `https://` (`portaal/portaal.js:1139-1145`). Een bericht van een mens geeft via een trigger in de database een melding in de inbox van wie het aangaat (`migraties/1105-inbox-breed.sql:65-70`).
- **Gegevens:** leest `learning.nieuws`; leest en schrijft `learning.nieuws_gelezen`.
- **Toets:** `learning/toets.mjs:1149-1162`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `nieuwsVoor` | `team/jedag.mjs:92` |
| de tak `gelezen` | `team/jedag.mjs:200` |
| `nieuwsRegel` | `portaal/portaal.js:1136` |
| trigger `nieuws_inbox` | `migraties/1105-inbox-breed.sql:70` |
