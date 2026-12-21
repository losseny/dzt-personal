# Geheimen en koppelingen: gegevens

**Module:** [Geheimen en koppelingen](geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `externe_ref` | De koppeling van één intern object (`klant` of `project`) aan één extern id: `bron`, `scope`, `type`, `extern_id`, `intern_type`, `intern_id`, `methode` (`exacte_naam` of `handmatig`), `gekoppeld_door`, `gekoppeld_op`. Primaire sleutel op bron, scope, type en extern id; uniek op bron, scope, intern type en intern id | `migraties/006-koppelingen-en-flags.sql:13-25` | geschreven en gelezen door `koppeling.mjs:104-155`; ook gebruikt door andere modules (zie [inventaris/tabellen/gebruik-per-tabel.md](../../../inventaris/tabellen/gebruik-per-tabel.md)) |
| `externe_bron` | De laatst gelezen lijst uit de bron: `bron`, `scope`, `type`, `extern_id`, `titel`, `gelezen_op` | `migraties/006-koppelingen-en-flags.sql:28-36` | geschreven door `koppeling.mjs:104-107`; gelezen door `koppeling.mjs:131-136`, `koppeling.mjs:149`; ook gelezen door `dag/voorbereiding.mjs:238` en `kantoor/vraag.mjs:122` (andere modules) |
| `klant`, `project` | Stamdata; de koppeling leest id, naam en `actief` | niet van deze module | gelezen door `koppeling.mjs:111`, `koppeling.mjs:129-132` |
| `deal` | De kansen; de lijst leest id, naam, fase en klant | niet van deze module | gelezen door `koppeling.mjs:162-163` |
| `audit_event` | De audit; de koppeling schrijft drie acties | `migraties/004-audit-en-idempotentie.sql:3` | geschreven via `audit` (`hulp.mjs:18-20`) door `koppeling.mjs:122`, `koppeling.mjs:155` |
| `feature_flag` | De vlag `crm.postgres` | `migraties/006-koppelingen-en-flags.sql:3`; de rij in `migraties/1216-crm.sql:21` | gelezen via `crmAan` (`klanten/crm-db.mjs`, niet gelezen) |

De geheimenstore en `drive.mjs` gebruiken geen tabel.

## De bestanden van de store

- Eén bestand per geheim: `uren-<naam>.dpapi` in de map `ketting\geheimen` onder `%LOCALAPPDATA%`; zonder die omgevingsvariabele onder `%USERPROFILE%\AppData\Local` (`geheimen.mjs:15`, `geheimen.mjs:18-20`).
- De inhoud is de uitvoer van `ConvertFrom-SecureString` als tekst in UTF-8 (`geheimen.mjs:43-48`).
- Het commentaar zegt dat de map en het formaat gelijk zijn aan die van de store van het Command Center (`geheimen.mjs:1-2`) `[alleen documentatie]`.
- Een Google-toestemming is één JSON met `clientId`, `clientSecret` en `refreshToken` (`drive.mjs:54`).

## Namen van geheimen in de code

Alleen de naam van de plek; elke naam krijgt in de store `uren-` ervoor (`geheimen.mjs:18`). De lijst komt uit een zoekactie op letterlijke namen bij `leesGeheim`, `zetGeheim` en `heeftGeheim` en op constanten met `GEHEIM` of `SLEUTEL`; namen die uit een variabele worden samengesteld staan er niet volledig in.

| Naam | Geschreven door | Voorbeeld van een lezer |
|---|---|---|
| `postgres`, `postgres-eigenaar` | `setup.mjs:37-43` | `geheimen.mjs:106` (zelftoets); `db.mjs` (niet gelezen) |
| `harvest-token`, `harvest-account` | `sleutel-harvest.mjs:23-24` | `server.mjs:1755`, `server.mjs:1957` |
| `notion-lezen` | `sleutel-notion.mjs:28` | `koppeling.mjs:96`, `server.mjs:1734` |
| `notion-schrijven` | `sleutel-notion-schrijven.mjs:22` | `notion-notities.mjs:18` (constante) |
| `notion-cc` | niet gevonden in de repo `[onbekend]` | `server.mjs:1719`, `server.mjs:1737` |
| `google-drive` | `drive.mjs:54` via `sleutel-drive.mjs:19` | `drive.mjs:66`, `sleutel-drive-lezen.mjs:8` |
| `google-drive-lezen` | `sleutel-drive-lezen.mjs:13` | `server.mjs:1945` |
| `google-drive-amex` | `sleutel-drive-amex.mjs:14` | `amex/amex.mjs:470` |
| `google-drive-docmap` | `sleutel-drive-docmap.mjs:13` | `server.mjs:215` |
| `google-agenda` en de namen per persoon | `agenda.mjs:123`, `agenda.mjs:257` | `agenda.mjs:50` (de namen per persoon zijn niet gelezen) |
| `google-web` | `agenda.mjs:246` | `server.mjs:1739` |
| `backup-zin` | `sleutel-backup.mjs:20` | `backup.mjs` (niet gelezen) |
| `openai` | `sleutel-openai.mjs:15` | `server.mjs:2312` |
| `routes-api` | `sleutel-routes.mjs:22` | `vertrekadres.mjs:16` (constante) |
| `linear-lezen` | `scripts/mail.mjs:165` | `server.mjs:1716` |
| `mail-sleutel` | `scripts/mail.mjs:36`, `scripts/mail.mjs:45` | `server.mjs:479` |
| `vapid` | `scripts/mail.mjs:55` | `server.mjs:1728` |
| `mcp-agent` | `scripts/sleutel-mcp.mjs:11` | `server.mjs:1752`, `mcp-http.mjs:76` |
| `smtp-relay` | niet gevonden met een letterlijke naam `[onbekend]` | `server.mjs:1761` |
| `anthropic`, `bedrock` | `ai-route.mjs:199`, `ai-route.mjs:209` | `ai-route.mjs` (niet gelezen) |
| `cloudflare-kv` | `scripts/webaanvraag.mjs:33` | `server.mjs:2215` |

## Eenheden en vaste afspraken

- Een extern id is 32 hexadecimale tekens in kleine letters zonder streepjes (`koppeling.mjs:31-32`, `koppeling.mjs:145`).
- De `scope` van een rij is het id van de bron uit `NOTION_BRONNEN` (`koppeling.mjs:103`, `koppeling.mjs:146`); de `bron` is altijd de tekst `notion` (`koppeling.mjs:104`).
- De keuzelijst van kansen gebruikt `kans-<id>` als waarde (`koppeling.mjs:162`).
- Het geheim `mcp-agent` is 32 willekeurige bytes als `base64url` (`scripts/sleutel-mcp.mjs:11`); de server houdt er alleen de hash van bij (`server.mjs:418`).
- Tijden in `drive.mjs` en `geheimen.mjs` zijn milliseconden; `expires_in` van Google is in seconden (`drive.mjs:73`).
