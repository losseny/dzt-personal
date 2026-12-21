# MLW-16 Een concept bewaren met revisie en conflict

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke wijziging van een concept (ontvangers, onderwerp, tekst, handtekening aan of uit) wordt bewaard met de verwachte revisie. Is het concept intussen elders gewijzigd, dan komt er een conflict met de versie van de server. Elke revisie blijft bewaard.
- **Stand in v1:** aan (`mail/routes.mjs:834-856`). `[gecontroleerd]`.
- **Wie:** de eigenaar van het concept met een `editor`-grant op de mailbox (`mail/concepten.mjs:135-138`, `mail/concepten.mjs:164-169`). Het agent-account mag `PATCH /api/v1/drafts/:id` (`server.mjs:381`).
- **Schermen:** het opstelscherm `#concept/<id>` in Command met automatisch opslaan (`app.js:4482-4485`); Aanpassen op een voorstel (`app.js:5008`, `portaal/portaal.js:2101`); het losse venster (`mailclient/scherm.js:215`); de MCP-tool `concept_aanpassen` op een voorstel (`mcp-tools.mjs:182`).
- **Routes, functie of taak:** `PATCH /api/v1/drafts/:id` (`mail/routes.mjs:834-856`), `bewaar` (`mail/concepten.mjs:274-287`).
- **Regels:** ontvangers alleen `{name, email}` met een geldig adres, hooguit 100 per lijst, geen regeleinde in de naam, ontdubbeld over Aan, Cc en Bcc (`mail/concepten.mjs:19-30`, `mail/concepten.mjs:275-276`); onderwerp hooguit 1000 tekens op één regel, tekst hooguit 500.000, `signatureEnabled` verplicht (`mail/concepten.mjs:277`); samen hooguit 1.048.576 bytes, anders 413 (`mail/concepten.mjs:278`). Verwachte revisie verplicht; een weggegooid concept geeft 409 `draft_discarded`, een andere revisie 409 `draft_conflict` met de serverversie (`mail/concepten.mjs:170-174`). Bewaren wist de HTML-tekst (`mail/concepten.mjs:281-283`). Een rapport als bijlage keurt de facade (MLK-48): `rapportFout` (`mail/naar-gmail.mjs:61-68`, `mail/routes.mjs:845`).
- **Gegevens:** schrijft `mail_drafts`, `mail_draft_revisions` (alleen toevoegen, `migraties/106-mail-concepten.sql:53-61`), `operations`.
- **Toets:** `mail/toets.mjs:412` (twee apparaten).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bewaar`, `verwacht`, `revisie`, `keurAdressen` | `mail/concepten.mjs:274`, `mail/concepten.mjs:170`, `mail/concepten.mjs:154`, `mail/concepten.mjs:19` |
