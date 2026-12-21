# MLK-14 Een gesprek openen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gesprek met zijn berichten (nieuwste 50, oudere per 50 erbij), de kaart, wat eraan hangt (project, ticket, uren), het voorstel van de koppelregel, voor de eigenaar de open projectvoorstellen en een leesbewijs voor de getoonde inkomende berichten.
- **Stand in v1:** aan (`mail/routes.mjs:698-699`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft; zonder grant 404 (`mail/routes.mjs:336-342`). Het agent-account mag deze route (`server.mjs:382`).
- **Schermen:** Command `#gesprek/<id>` (`app.js:4079-4244`); het losse venster `/mail` (`mailclient/scherm.js:65-97`); ook bereikbaar via `/mail#<id>` (`mailclient/scherm.js:303`).
- **Routes, functie of taak:** `GET /api/v1/threads/:id?voor=` (`mail/routes.mjs:698-699`); `thread` (`mail/routes.mjs:334-373`); `werk.context` (`mail/werk.mjs:69-90`); `koppelVoorstel` (buiten deze module).
- **Regels:** een gesprek met alleen uitgaande of gearchiveerde berichten opent wel, zonder kaart (`mail/routes.mjs:337-341`). Hooguit 50 berichten, 20 000 tekens per bericht en 100 000 in totaal; inkorten wordt gemeld (`mail/routes.mjs:343`, `mail/routes.mjs:352-357`). Concepten en verwijderde berichten staan er niet in (`mail/routes.mjs:348`). Het leesbewijs dekt alleen de getoonde inkomende berichten, is 15 minuten geldig en hoort bij de generatie van de verbinding (`mail/routes.mjs:360-369`). Projectvoorstellen alleen voor de eigenaar (`mail/routes.mjs:699`). Uren in de context: eigen uren, of alle met `uur.alle.lezen` (`mail/werk.mjs:77-80`). Een ticket uit Service toont zijn stand van nu (`mail/werk.mjs:74-76`, `mail/werk.mjs:83`). In Command staat het laatste inkomende en het laatste bericht open, de rest ingeklapt (`app.js:4097-4099`).
- **Gegevens:** leest `mail_threads`, `mail_messages`, `mail_samenvatting`, `mail_read_receipts`, `gmail_connections`, `mail_thread_projects`, `project`, `klant`, `externe_ref`, `mail_thread_linear`, `werkitem`, `mail_time_entries`, `uur`, `gebruiker`, `taak`; schrijft `mail_read_tokens`.
- **Toets:** `mail/toets.mjs:179`, `mail/toets.mjs:231`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `thread`, `'GET /threads/:id'`, `werk.context` | `mail/routes.mjs:334`, `mail/routes.mjs:698`, `mail/werk.mjs:69` |
| `toonGesprek`, `toon` (venster) | `app.js:4079`, `mailclient/scherm.js:65` |
