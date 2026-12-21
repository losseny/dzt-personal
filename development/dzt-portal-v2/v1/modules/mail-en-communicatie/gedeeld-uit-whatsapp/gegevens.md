# Gedeeld uit WhatsApp: gegevens

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `deel_toestel` | Een sleutel per toestel: `id`, `label` (1 tot 40 tekens), `hash` (SHA-256, 32 bytes, uniek), `actief` | `migraties/1152-deel.sql:5-9` | Gelezen door `deel/routes.mjs:32` (DEL-01); geschreven en gelezen door `scripts/deel.mjs:20`, `scripts/deel.mjs:24`, `scripts/deel.mjs:27` (DEL-11) |
| `deelbericht` | Een gedeeld bericht: `tekst` (1 tot 10000 tekens), `gemaakt`, `status` (`wacht`, `bezig`, `klaar`, `fout`, `ticket`, `weg`), `bezig_op`, `voorstel` (jsonb), `werkitem_id` (naar `werkitem`), `fout_code` (hooguit 60 tekens). Gedeeltelijke index op `id` waar `status = 'wacht'` | `migraties/1152-deel.sql:11-20` | Geschreven door `deel/routes.mjs:48`, `deel/routes.mjs:56`, `deel/routes.mjs:60`, `deel/routes.mjs:68`, `deel/routes.mjs:72`, `deel/routes.mjs:102`, `deel/routes.mjs:121`, `deel/routes.mjs:129`, `deel/routes.mjs:137`; gelezen door `deel/routes.mjs:83`, `deel/routes.mjs:90-93`, `scripts/deel.mjs:28` |
| `werkitem` | Het ticket uit Maak ticket, met `bron = 'deel'` en `bron_ref = 'deel:<id>'`. De migratie voegt `deel` toe aan `werkitem_bron_check` | Tabel in een eerdere migratie (niet gelezen); de bron in `migraties/1152-deel.sql:22-24` | Geschreven via `maakTicket` (`deel/routes.mjs:119-120`, `werk/routes.mjs:106-108`); gelezen voor de sleutel (`deel/routes.mjs:92`, `deel/routes.mjs:111`) |
| `klant` | Actieve klanten voor de prompt; bestaan van een klant bij Maak ticket | Niet in deze module | Gelezen door `deel/routes.mjs:64`, `deel/routes.mjs:116` |
| `audit_event` | `deel.nieuw`, `deel.ticket`, `deel.weg` | Niet in deze module | Geschreven via `audit` (`hulp.mjs:18-20`; `deel/routes.mjs:103`, `deel/routes.mjs:122`, `deel/routes.mjs:130`) |
| `feature_flag` | De schakelaars `werk` en `werk.schrijver` | Niet in deze module | Gelezen via `vlag` (`hulp.mjs:33`; `deel/routes.mjs:113`) |

De teamlijst voor de toewijzing komt uit de query `TEAM` (`deel/routes.mjs:118`, uitgevoerd vanuit `werk/routes.mjs:36`); welke tabellen die leest, is niet nagegaan `[onbekend]`.

## Rechten in de database

De runtime (`dzt_uren`) mag op `deelbericht` lezen, toevoegen en wijzigen, niet wissen; op `deel_toestel` niet toevoegen, wijzigen of wissen (`migraties/1152-deel.sql:26-31`, `deel/toets.mjs:51-52`).

## Eenheden en vaste afspraken

- `voorstel` is JSON met `zaak` (boolean), `titel` (hooguit 200 tekens), `klant_id` (id uit de lijst of null), `omschrijving` (hooguit 2000), `prioriteit` (0 tot 4) en `waarom` (hooguit 300) (`deel/kern.mjs:56-62`).
- Prioriteit: 0 geen, 1 urgent, 2 hoog, 3 normaal, 4 laag (`deel/kern.mjs:37`, `werk/scherm.js:189`).
- `gemaakt` is een `timestamptz`; bij delen uit de wachtrij de tijd van het toestel (`deel/routes.mjs:102`).
- De tekst gaat zonder NUL-tekens en met `\n` als regeleinde de database in (`deel/kern.mjs:26`).
- Er is geen opruimtaak voor `deelbericht` gevonden: zoeken op `deelbericht` in de repo geeft alleen `deel/`, `scripts/deel.mjs` en de migratie.
