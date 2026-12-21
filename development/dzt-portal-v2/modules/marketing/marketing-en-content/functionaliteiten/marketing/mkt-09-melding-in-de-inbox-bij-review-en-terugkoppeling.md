# MKT-09 Melding in de inbox bij review en terugkoppeling

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** gaat een post naar de review van de eigenaar, dan krijgt de eigenaar een melding; bij aanpassen of akkoord krijgt de auteur er een. Alleen de titel en wie het deed.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). Een push bij deze melding is niet gebouwd volgens `CLAUDE.md:2771` `[alleen documentatie]`. `[gecontroleerd]`.
- **Wie:** de ontvanger is de eigenaar of de auteur van de post.
- **Schermen:** het belletje (`/inbox.js`), alleen voor wie niet de rol `marketing` heeft (`marketing/scherm.js:283-284`); een melding linkt naar `/marketing#post/<id>` (`portaal/portaal.js:213-214`).
- **Routes, functie of taak:** `meld` in `POST /api/marketing/:id/status` (`marketing/routes.mjs:50-51`, `marketing/routes.mjs:120-123`), via de databasefunctie `inbox_meld` (`migraties/1080-inbox.sql:25`).
- **Regels:** soort `post`, app `marketing`, pad `#post/<id>`, sleutel `post:<id>:<status>:<row_version>` (`marketing/routes.mjs:50-51`, `marketing/routes.mjs:120`); een nieuwe ronde is daardoor een nieuwe melding (toets `marketing/toets.mjs:144`). De eigenaar wordt gezocht op e-mail, actief en geen agent (`marketing/routes.mjs:121`). Bij een auteur zonder id volgt geen melding (`marketing/routes.mjs:50`). De database staat soort `post` en app `marketing` toe sinds `migraties/1160-marketing.sql:71-74`. Het scherm van de rol `marketing` laadt de inbox niet (`marketing/scherm.js:283`; `CLAUDE.md:2765`), maar een auteur met die rol krijgt de melding wel in de tabel `inbox` (`marketing/routes.mjs:123`; toets `marketing/toets.mjs:142`).
- **Gegevens:** schrijft `inbox` (via `inbox_meld`); leest `gebruiker`.
- **Toets:** `marketing/toets.mjs:136-144`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meld` | `marketing/routes.mjs:50` |
| `inbox_meld` | `migraties/1080-inbox.sql:25` |
| `inboxHref` | `portaal/portaal.js:213` |
