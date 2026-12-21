# MLW-20 Een concept in Gmail zetten

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klik van de gebruiker zet het systeem een concept uit DZT als concept in Gmail: in het bestaande gesprek, met de handtekening van het concept en het citaat eronder. Er wordt nooit verzonden. Een bijlage (rapport, inkoopquote of urenoverzicht) wordt vers gelezen en meegegeven.
- **Stand in v1:** aan (`mail/routes.mjs:859-875`). `[gecontroleerd]`.
- **Wie:** de eigenaar van het concept met een `editor`-grant (`mail/naar-gmail.mjs:78-80`) en een eigen Gmail-koppeling voor concepten (`mail/naar-gmail.mjs:83`). Het agent-account mag deze route, maar nooit voor een voorstel (403 `voorstel_alleen_klik`) en nooit naar een nieuw adres (`server.mjs:382`, `mail/routes.mjs:861-866`, `mail/adrescheck.mjs:54-58`).
- **Schermen:** Zet in Gmail in het opstelscherm (`app.js:4564`), op een voorstel in de stapel (`app.js:4794`) en in het portaal (`portaal/portaal.js:2079`); werklijst Goed (`app.js:6055`); het losse venster (`mailclient/scherm.js:218`); de MCP-tool `concept_maken` (`mcp-tools.mjs:166`). Ook `voerConceptUit` (MLW-23) en `payroll/payroll.mjs:242` roepen `zetInGmail` aan.
- **Routes, functie of taak:** `POST /api/v1/drafts/:id/gmail` (`mail/routes.mjs:859-875`); `zetInGmail` (`mail/naar-gmail.mjs:72-76`), `zetInGmailEen` (`mail/naar-gmail.mjs:77-112`), `haalBijlage` (`mail/naar-gmail.mjs:32-46`), `rapportFout` (`mail/naar-gmail.mjs:61-68`), `bijlageNamen` (`mail/naar-gmail.mjs:48-54`).
- **Regels:** één aanroep tegelijk per concept, anders `al_bezig` (`mail/naar-gmail.mjs:71-75`). Niet bij een weggegooid concept of zonder ontvanger (`mail/naar-gmail.mjs:82`, `mail/naar-gmail.mjs:84-85`). Staat dezelfde revisie al in Gmail en bestaat hij nog, dan geen tweede (`bestond`) (`mail/naar-gmail.mjs:86`). Een nieuwe revisie geeft een nieuw Gmail-concept; het vorige wordt genoemd, niet weggegooid (`mail/naar-gmail.mjs:7-8`, `mail/naar-gmail.mjs:111`). Een nieuw concept (modus `new`) krijgt geen gesprek (`mail/naar-gmail.mjs:101`). Het citaat zonder eigen `> ` en met herstelde tekens (`mail/naar-gmail.mjs:16-18`). Een rapport alleen naar de klant van de klantkaart of zijn tussenklant; onbekend of een andere klant: geen bijlage (`mail/naar-gmail.mjs:55-68`, `mail/naar-gmail.mjs:91-93`). Bijlage hooguit `BIJLAGE_MAX` (5 MB), anders `bijlage_te_groot` (`mail/naar-gmail.mjs:23`, `mail/naar-gmail.mjs:45`). Na het zetten de bijlage teruglezen; ontbreekt hij, dan telt de revisie niet als in Gmail (`mail/naar-gmail.mjs:104-110`). Een tweelingadres weigert `gmail.mjs` (`CLAUDE.md:437-439`) `[alleen documentatie]` voor deze plek; de import staat in `gmail.mjs:22`.
- **Gegevens:** leest `mail_drafts`, `mail_threads`, `mailbox_grants`, `klant_document`, `klant`; schrijft `mail_drafts.provider_sync_state`, `gmail_draft_id`, `gmail_revision`, `gmail_op` (`mail/naar-gmail.mjs:103`; kolommen uit `migraties/120-mail-concept-naar-gmail.sql:4-9`).
- **Toets:** `mail/toets.mjs:1377` (concept in Gmail zetten); `voorstel-toets.mjs:203` (Zet in Gmail op een voorstel).
- **Zekerheid:** `[gecontroleerd]` voor `mail/naar-gmail.mjs`; de functies `concept`, `conceptBestaat`, `conceptLees` en `pdfDelen` van de koppeling staan in `gmail.mjs` en zijn hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetInGmail`, `zetInGmailEen`, `haalBijlage`, `rapportFout` | `mail/naar-gmail.mjs:72`, `mail/naar-gmail.mjs:77`, `mail/naar-gmail.mjs:32`, `mail/naar-gmail.mjs:61` |
| De route in de facade | `mail/routes.mjs:859` |
