# INK-20 De bijlage openen

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bijlage van de factuurmail openen, vers uit Gmail; hij wordt niet bewaard.
- **Stand in v1:** aan; werkt alleen voor rijen met een lokaal bericht (`bericht_id`) en een lijst `bijlagen`
  (`inkoop/inkoop.mjs:419-421`). Een rij die de labelronde zelf maakte, krijgt geen `bijlagen` (`inkoop/inkoop.mjs:148-150`, standaard
  `'[]'` in `migraties/1059-inkoopfactuur.sql:14`).
- **Wie:** `factuur.lezen` (`inkoop/inkoop.mjs:416`) en een koppeling met de mailbox van het bericht (`mailbox_grants`)
  (`inkoop/inkoop.mjs:419-420`).
- **Schermen:** Geld › Inkoop, knop Bijlage (of Bijlage 1, 2, …) voor pdf, png en jpeg (`sales/schermen.js:1730`,
  `sales/schermen.js:1749-1750`).
- **Routes, functie of taak:** `GET /api/inkoop/:id/bijlage?deel=…` (`inkoop/inkoop.mjs:415-433`).
- **Regels:**
  - `deel` is 1 tot 80 cijfers en punten (`inkoop/inkoop.mjs:418`).
  - Het deel moet in de `bijlagen` van de rij staan; niet in de schaduw; het bericht niet in SPAM of TRASH (`inkoop/inkoop.mjs:421-422`).
  - Gmail geeft 404 of `gmail_not_allowed`: 404; een andere fout 502; in het log alleen een code (`inkoop/inkoop.mjs:425-429`).
  - Alleen pdf, png of jpeg (`bestandSoort`, geen `pkpass`), anders 415 (`inkoop/inkoop.mjs:430-431`).
  - Bestandsnaam `inkoopfactuur-<id>.<ext>` (`inkoop/inkoop.mjs:432`).
- **Gegevens:** leest `inkoopfactuur`, `mail_messages`, `mailbox_grants`, `app_users`.
- **Toets:** `inkoop/toets.mjs:240-244`.
- **Zekerheid:** `[gecontroleerd]`. `bestandSoort` (`dag/routes.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/inkoop/:id/bijlage'` | `inkoop/inkoop.mjs:415` |
| Knop Bijlage | `sales/schermen.js:1749` |
