# ZOE-15 Een melding maken: de functie `inbox_meld`

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem legt een melding voor één persoon vast. Dat gebeurt in de database zelf, met één functie die alle schrijvers gebruiken: de triggers van deze module en de code van andere modules.
- **Stand in v1:** aan.
- **Wie:** het systeem. Een melding gaat alleen naar een actief account dat niet de rol `agent` of `klant` heeft (`migraties/1222-mijn-gesprek.sql:19-23`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de databasefunctie `inbox_meld(g, s, t, d, a, p, k)`: ontvanger, soort, titel, door, app, pad en sleutel (`migraties/1080-inbox.sql:25`; laatste versie `migraties/1222-mijn-gesprek.sql:19-23`). Hulpfuncties: `inbox_ik()` (`migraties/1080-inbox.sql:21`) en `inbox_naam(g)` (`migraties/1080-inbox.sql:22`).
- **Regels:**
  - Nooit een melding aan wie de wijziging zelf deed: de ontvanger moet verschillen van `inbox_ik()` (`migraties/1222-mijn-gesprek.sql:22`).
  - `inbox_ik()` leest de instelling `dzt.ik` van de transactie (`migraties/1080-inbox.sql:21`). De mutatielaag van de server zet die bij elke mutatie op het id van de gebruiker (`server.mjs:1152`). Buiten die laag is hij leeg; dan valt niemand af als "zelf" (`migraties/1080-inbox.sql:20`).
  - Eén regel per gebeurtenis per persoon: bestaat de combinatie van ontvanger en sleutel al, dan gebeurt er niets (`ON CONFLICT DO NOTHING`, `migraties/1222-mijn-gesprek.sql:23`; `UNIQUE (gebruiker_id, sleutel)`, `migraties/1080-inbox.sql:16`).
  - De titel wordt afgekapt op 300 tekens en `door` op 200 tekens (`migraties/1222-mijn-gesprek.sql:21`).
  - De tabel dwingt af: titel 1 tot 300 tekens, `door` hooguit 200 tekens, sleutel hooguit 80 tekens (`migraties/1080-inbox.sql:9-13`), het pad in de vorm `#` met 1 tot 60 letters, cijfers, `/`, `_`, `.` of `-` (`migraties/1105-inbox-breed.sql:12-13`).
  - De soort moet in de lijst van de tabel staan. De lijst is in stappen uitgebreid: `taak`, `opmerking`, `genoemd`, `chat`, `beller`, `uren`, `opdracht`, `nieuws`, `project`, `post`, `feedback`, `update`, `aanvraag` (`migraties/1225-webaanvraag.sql:28-30`), daarna `ontvangst` (`migraties/1260-ontvangst.sql:42-43`), `werknemer` (`migraties/1293-werknemers.sql:47-48`), `escalatie` (`migraties/1390-support-escalatie.sql:37-38`), `beveiliging` (`migraties/1445-securitybot-melding.sql:22-23`), `licentie` (`migraties/1470-licenties-overzicht.sql:23-24`) en `verlof` (`migraties/1550-verlof.sql:47-48`).
  - De app moet in de lijst staan: `service`, `projecten`, `uren`, `learning`, `portaal`, `marketing`, `sales` (`migraties/1225-webaanvraag.sql:26-27`), daarna `onderweg` (`migraties/1260-ontvangst.sql:49-50`) en `licenties` (`migraties/1470-licenties-overzicht.sql:29-30`).
  - In een regel staat alleen de titel van het item en wie het deed, nooit de tekst van een opmerking (`migraties/1080-inbox.sql:4`). Dat is een afspraak voor de schrijvers; de functie zelf controleert de inhoud van de titel niet.
  - Drie modules schrijven rechtstreeks in de tabel, zonder `inbox_meld`: `werknemers/routes.mjs:118`, `licentie/licentie.mjs:293` en `licentie/licentie.mjs:473`, `verlof/routes.mjs:167`. Of zij dezelfde regels toepassen, is niet nagelezen `[onbekend]`; zie [koppelingen](../../koppelingen.md).
- **Gegevens:** schrijft `inbox`; leest `gebruiker`.
- **Toets:** `inbox/toets.mjs` (regels 36-38, 58-69).
- **Zekerheid:** `[gecontroleerd]` voor de functie en de tabel. De latere uitbreidingen van de lijsten (1260 tot en met 1550) zijn alleen op de regel met de naam van de soort of app gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tabel `inbox` | `migraties/1080-inbox.sql:5-18` |
| `inbox_meld` (eerste versie) | `migraties/1080-inbox.sql:25-29` |
| `inbox_meld` (geldende versie) | `migraties/1222-mijn-gesprek.sql:19-23` |
| `inbox_ik`, `inbox_naam` | `migraties/1080-inbox.sql:21-22` |
| `set_config('dzt.ik', …)` | `server.mjs:1152` |
