# KLA-18 Klanten samenvoegen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een dubbele klant gaat op in een andere: alles wat naar de klant verwijst verhuist, de oude klant gaat uit met `samengevoegd_in`; er wordt niets verwijderd.
- **Stand in v1:** aan, zonder flag (`klanten/routes.mjs:383-391`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar: `cc.eigenaar`, het e-mailadres van `EIGENAAR` en niet het agent-account (`klanten/routes.mjs:384`, `server.mjs:316`).
- **Schermen:** Command `#klant/<id>`, knop Samenvoegen bij een actieve klant (`app.js:9143`), venster `klantSamenvoegVenster` (`app.js:2971-2986`).
- **Routes, functie of taak:** `POST /api/klanten/:id/samenvoegen` (`klanten/routes.mjs:383`); het werk zelf in `voegKlantenSamen` van de module Projecten (`werk/dubbel.mjs:78-102`).
- **Regels:** `naar` is een positief geheel getal (`klanten/routes.mjs:385`); alleen in een transactie (`klanten/routes.mjs:386`); in `voegKlantenSamen`: niet met zichzelf, niet als een van beide al samengevoegd is, niet als de doelklant via deze klant loopt, niet bij facturen die niet geannuleerd zijn of een account in Mijn DZT, niet als beide een eigen klantpagina hebben (`werk/dubbel.mjs:79-89`); elke verwijzing naar `klant` verhuist, behalve `dossier_notion` (`werk/dubbel.mjs:70`, `werk/dubbel.mjs:91-94`); de klantpagina gaat mee als alleen de oude klant er een had (`werk/dubbel.mjs:96-99`); de oude klant krijgt "(samengevoegd in <id>)" achter de naam (`werk/dubbel.mjs:100`). Audit `klant.samengevoegd` met het doel en de tellingen (`klanten/routes.mjs:388`); de lezing van KLA-10 wordt gewist (`klanten/routes.mjs:389`). Het scherm stuurt een eigen Idempotency-Key mee (`app.js:2975`, `app.js:2979`).
- **Gegevens:** schrijft `klant` (`samengevoegd_in`, `migraties/1282-integrator-per-project.sql:9`), elke tabel met een verwijzing naar `klant`, `externe_ref`, `audit_event`.
- **Toets:** `werk/toets-nieuwproject.mjs:88-106`.
- **Zekerheid:** `[gecontroleerd]` voor de route; `verplaats` in `werk/dubbel.mjs` is niet helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanten/:id/samenvoegen'` | `klanten/routes.mjs:383` |
| `voegKlantenSamen` | `werk/dubbel.mjs:78` |
| `klantSamenvoegVenster` | `app.js:2972` |
