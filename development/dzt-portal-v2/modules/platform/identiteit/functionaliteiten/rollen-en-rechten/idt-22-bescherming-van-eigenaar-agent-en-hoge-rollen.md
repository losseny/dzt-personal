# IDT-22 Bescherming van het eigenaarsaccount, het agent-account en de hoge rollen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder die niet de eigenaar is, kan het account van de eigenaar en het agent-account niet wijzigen en kan niemand de rol admin of techlead geven.
- **Stand in v1:** aan (`server.mjs:398`, `server.mjs:401-407`).
- **Wie:** geldt voor iedereen met `beheer.accounts` die niet de eigenaar is.
- **Schermen:** Command, Accounts; het scherm toont de foutmelding van de server (`app.js:2935`).
- **Routes, functie of taak:** geen eigen route; `accountVoor` (`server.mjs:401-407`) en `magRolGeven` (`server.mjs:397-399`), gebruikt in `POST /api/gebruikers` (`server.mjs:755`), `PUT /api/gebruikers/:id` (`server.mjs:771-772`), `POST /api/gebruikers/:id/toegang` (`server.mjs:792`) en `POST /api/gebruikers/:id/ontkoppel` (`server.mjs:802`).
- **Regels:** `accountVoor` vergrendelt de rij en geeft 403 als het account dat van de eigenaar is en de aanvrager niet (`server.mjs:402-404`). Hij geeft ook 403 als het de rol `agent` heeft en de aanvrager niet de eigenaar is (`server.mjs:405`). De rollen admin en techlead (`HOGE_ROLLEN`, `server.mjs:397`) geeft alleen de eigenaar, niet via het agent-account; een account dat de rol al heeft houdt hem bij een andere wijziging (`server.mjs:398`). De foutmelding bevat een naam (`server.mjs:399`, niet overgenomen). De eigenaar wordt herkend aan het e-mailadres in `EIGENAAR` (`server.mjs:316`). Met het tweede slot dicht heeft het account van de eigenaar een ander e-mailadres en geen `beheer.`-rechten (`eigenaarslot/slot.mjs:32`, `eigenaarslot/slot.mjs:43`).
- **Gegevens:** leest `gebruiker`.
- **Toets:** `toets.mjs:378-394` (hoge rollen); `toets.mjs:423-434` (het eigenaarsaccount).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `accountVoor` | `server.mjs:401` |
| `HOGE_ROLLEN`, `magRolGeven` | `server.mjs:397-398` |
| `EIGENAAR` | `server.mjs:316` |
