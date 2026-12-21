# MLW-32 Pas aan: de nieuwe tekst bewaren in het Gmail-concept

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klik Bewaar krijgt het concept in Gmail de nieuwe tekst, met de handtekening en het oude citaat, in hetzelfde gesprek. Daarna leest de server terug of het concept in hetzelfde gesprek bleef. Nooit versturen, nooit iets weggooien.
- **Stand in v1:** aan (`mail/routes.mjs:824-830`). `[gecontroleerd]`.
- **Wie:** wie een Gmail-koppeling voor concepten heeft (`mail/stapel.mjs:188`). Het agent-account mag deze route (`server.mjs:381`).
- **Schermen:** Command, Bewaar na Pas aan (`app.js:5009`); het portaal (`portaal/portaal.js:2047`); de MCP-tool `concept_aanpassen` (`mcp-tools.mjs:188`).
- **Routes, functie of taak:** `POST /api/v1/concepten/bewaar` (`mail/routes.mjs:824-830`); `bewaarConcept` (`mail/stapel.mjs:306-343`).
- **Regels:** tekst verplicht, hooguit 20.000 tekens (`mail/stapel.mjs:307-308`); vers gelezen zoals bij Pas aan (`mail/stapel.mjs:309-311`); een ontvanger verplicht (`mail/stapel.mjs:312`). Ontbreken In-Reply-To en References, dan die van het laatste bericht in het gesprek (`mail/stapel.mjs:313-319`). Een bijlage gaat alleen opnieuw mee als het precies de ene PDF is waarvan DZT de verwijzing heeft; anders `heeft_bijlage` en er wordt niets overschreven (`mail/stapel.mjs:302-304`, `mail/stapel.mjs:320-326`). Na het bijwerken teruglezen: `gelijk` als het gesprek hetzelfde bleef; staat de bijlage er niet in, dan `bijlage_niet_teruggelezen` (`mail/stapel.mjs:331-341`). Een concept van DZT zelf krijgt de tekst ook in `mail_drafts` (`mail/stapel.mjs:337-339`). In het log alleen `gelijk` en de stand van de bijlage (`mail/stapel.mjs:340`).
- **Gegevens:** schrijft `mail_drafts` (tekst, revisie, `gmail_revision`); leest `mail_messages`.
- **Toets:** `mail/toets.mjs:3220`.
- **Zekerheid:** `[gecontroleerd]`. `conceptBijwerken` staat in `gmail.mjs` en is hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bewaarConcept` | `mail/stapel.mjs:306` |
