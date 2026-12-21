# MLW-18 Handtekeningen beheren en in een concept zetten

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per mailbox een eigen handtekening uit vaste velden (afsluiting, naam, bedrijf, functie, telefoon, e-mail, extra tekst, hooguit vijf links). De server maakt er platte tekst en HTML van. Een concept krijgt een momentopname; de gebruiker kan de huidige handtekening expliciet in één concept zetten.
- **Stand in v1:** aan (`mail/routes.mjs:857`, `mail/routes.mjs:877-879`). `[gecontroleerd]`.
- **Wie:** de eigenaar van de handtekening met een `editor`-grant op de mailbox (`mail/concepten.mjs:186-187`, `mail/concepten.mjs:198`, `mail/concepten.mjs:207`).
- **Schermen:** Command, mailinstellingen, formulier Handtekening per mailbox (`app.js:4399`, `app.js:5056-5080`); het opstelscherm, knop voor de huidige handtekening (`app.js:4539-4543`).
- **Routes, functie of taak:** `GET /api/v1/signatures` met een voorstel (`mail/routes.mjs:877`, `mail/concepten.mjs:185-189`); `POST /api/v1/signatures` en `PATCH /api/v1/signatures/:id` (`mail/routes.mjs:878-879`, `mail/concepten.mjs:190-217`); `POST /api/v1/drafts/:id/signature` (`mail/routes.mjs:857`, `mail/concepten.mjs:290-300`).
- **Regels:** naam van de handtekening 1 tot 80 tekens (`mail/concepten.mjs:191`); velden op één regel hooguit 200 tekens, extra hooguit 1000, een geldig e-mailadres, telefoon alleen cijfers en `+ ()./-` van 4 tot 40 tekens, hooguit vijf links met `https` zonder inloggegevens en een label tot 40 tekens (`mail/concepten.mjs:93-108`). HTML met tabellen en inline stijl, het logo van de openbare website (`mail/concepten.mjs:109-131`). Nieuw: standaard tenzij `isDefault` false; bewerken zonder `isDefault` houdt de stand; één standaard per eigenaar en mailbox (`mail/concepten.mjs:193-210`, `migraties/106-mail-concepten.sql:19`). Verwachte revisie: 0 bij nieuw, anders gelijk aan de bestaande, anders 409 `signature_conflict` (`mail/concepten.mjs:199`, `mail/concepten.mjs:208`). Audit `signature.created` of `signature.updated` (`mail/concepten.mjs:214`). Het voorstel komt uit een vaste lijst per adres (`mail/concepten.mjs:86-91`, `mail/concepten.mjs:189`; namen niet overgenomen). Een concept meldt `outdated` als het profiel nieuwer is dan de momentopname (`mail/concepten.mjs:142`).
- **Gegevens:** schrijft `mail_signatures`, `mail_drafts`, `mail_draft_revisions`, `audit_events`, `operations`.
- **Toets:** `mail/toets.mjs:382` (handtekening), `mail/toets.mjs:438` (wijzigen raakt bestaande concepten niet).
- **Zekerheid:** `[gecontroleerd]`. `CLAUDE.md:424-426` zegt dat de standaardhandtekening uit Gmail komt en een wijziging in Instellingen bij de volgende sync weer Gmail wordt; dat staat in `gmail.mjs` (module mail-kern, MLK-53).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurHandtekening`, `maakHandtekening`, `handtekeningOpslaan`, `handtekeningInConcept` | `mail/concepten.mjs:93`, `mail/concepten.mjs:112`, `mail/concepten.mjs:190`, `mail/concepten.mjs:290` |
| `handtekeningFormulier` | `app.js:5056` |
