# VND-43 De reisbijlage

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één instapkaart of voucher uit een reismail, vers uit Gmail op de klik. Zonder deel een doorverwijzing naar de link voor inchecken of de instapkaart, anders naar de mail in Gmail.
- **Stand in v1:** aan (`dag/routes.mjs:757-784`).
- **Wie:** alleen de eigenaar.
- **Schermen:** de reiskaart (`jedag.js:191-192`).
- **Routes, functie of taak:** `GET /api/reisbijlage?id=&deel=` (`dag/routes.mjs:765`); `BIJLAGE_SQL` (`dag/routes.mjs:158`), `pasLink`, `gmailLink` (`dag/reis.mjs:138`, `dag/reis.mjs:166`).
- **Regels:**
  - Alleen een bijlage bij een inkomend reisbericht in de eigen mailbox, anders 404 (`dag/routes.mjs:154-163`, `dag/routes.mjs:770-771`).
  - Alleen PDF, PNG, JPEG of een Wallet-pas op de eerste bytes, anders 415 (`dag/routes.mjs:165-173`, `dag/routes.mjs:781-782`).
  - De link alleen https op een vast reisdomein van de afzender; nooit bewaard (`dag/routes.mjs:761-763`, `dag/reis.mjs:132-138`).
- **Gegevens:** leest `mail_messages`, `mailboxes`, `mailbox_grants`, `app_users`.
- **Toets:** `dag/toets-reis.mjs:192`, `dag/toets-reis.mjs:210`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/reisbijlage`, `bestandSoort` | `dag/routes.mjs:765`, `dag/routes.mjs:166` |
