# Verslag en opnames: regels en grenzen

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module altijd afdwingt

- **Geen AI in Wispr en verslag.** Beide zijn een regel: `wispr/lezer.mjs:6`, `verslag/verslag.mjs:6`; soort `regel` in `achtergrond.mjs:46`. Stemnotitie en idee gebruiken wel een model (soort `ai`, `achtergrond.mjs:40`, `achtergrond.mjs:46`), zonder gereedschap (`stemnotitie/kern.mjs:72`, `idee/routes.mjs:8`).
- **Nooit versturen.** Het verslag maakt alleen een voorstel in DZT Mail; Gmail wordt niet aangeroepen (`verslag/verslag.mjs:15-16`).
- **Ontvangers nooit van een model.** Alleen uit de uitnodiging in de agenda (`verslag/verslag.mjs:16-17`, `verslag/verslag.mjs:83-93`).
- **Nooit privé.** Een Wispr-meeting met een privétitel wordt niet opgehaald (`wispr/lezer.mjs:128`); een privé-notitie krijgt geen verslag (`verslag/verslag.mjs:238`); een privé-afspraak telt niet als uitnodiging (`verslag/verslag.mjs:67-68`).
- **Schadelijk blijft privé.** Een stemnotitie met een oordeel of iets persoonlijks, of na drie onbruikbare antwoorden, wordt een privé-notitie zonder klant, te beoordelen door de maker (`stemnotitie/kern.mjs:124`, `stemnotitie/routes.mjs:105-107`). Het agent-account ziet geen privé-notitie (`notities.mjs:44`, module `notities`).
- **Het model stelt voor, de server beslist.** Een klant- of project-id buiten de kandidaten wordt verworpen; koppelen pas vanaf 0,7 (`stemnotitie/kern.mjs:107-128`).
- **Geheimen niet naar het model.** Maskeren vóór de prompt; de originelen alleen voor de maker (`stemnotitie/kern.mjs:32-35`, `notities.mjs:122`).
- **Alleen tekst van de laptop.** De laptop stuurt uuid, tekst en tijd; de audio blijft in het geheugen van de laptop of gaat naar de Whisper-API (`stemnotitie/laptop/dzt_stem.py:5-6`, `stemnotitie/laptop/dzt_stem.py:177`).
- **De idee-opname gaat naar geen spraakdienst.** Uitschrijven op de server (`idee/spraak.mjs:1-2`).

## Sleutels en toegang vóór de identiteit

- `POST /api/idee`, `POST /api/stemnotitie` en `GET /api/stemnotitie/:uuid` worden behandeld vóór de aanmelding, met een eigen sleutel per toestel; zonder geldige sleutel hetzelfde antwoord als een route die niet bestaat (`server.mjs:1453-1472`).
- Elke soort toestel heeft een eigen tabel en sleutel, los van `locatie_toestel` en het seintje (`migraties/971-idee.sql:2`, `migraties/1040-stemnotitie.sql:5`, `idee/routes.mjs:5-6`).
- Alleen de SHA-256 van een sleutel staat in de database (`locatie/kern.mjs:58`, `scripts/idee.mjs:36`, `scripts/stemnotitie.mjs:22`).
- De app-rol `dzt_uren` mag geen toestel invoegen; voor `idee_toestel` ook niet wijzigen of wissen (`migraties/971-idee.sql:24-25`, `migraties/1040-stemnotitie.sql:38-39`).
- Een ingetrokken laptop krijgt 403; een ingetrokken iPhone valt door (`stemnotitie/routes.mjs:33`, `server.mjs:1469`, `idee/routes.mjs:34-36`).
- De Wispr-login bestaat alleen voor de eigenaar, niet voor het agent-account (`wispr/lezer.mjs:165`).

## Idempotentie: nooit dubbel

| Wat | Hoe | Vindplaats |
|---|---|---|
| Een Wispr-meeting | Rij per `meeting_id`; vaste `uuid` voor de notitie | `wispr/lezer.mjs:122`, `wispr/lezer.mjs:32-35`, `wispr/lezer.mjs:140`, `wispr/lezer.mjs:144` |
| Het verslag | `taken` gezet = deel 1 klaar; `ON CONFLICT (klant_id, pdf_sha256)` | `verslag/verslag.mjs:222`, `verslag/verslag.mjs:160` |
| Een taak uit een stap | `projectstap.dossier_item_id` uniek | `migraties/1056-verslag.sql:23`, `verslag/verslag.mjs:174` |
| Het recap-voorstel | Sleutel `<notitie_id>:verslag` in `notitie_mail`; vaste sleutel per meeting voor het concept | `verslag/verslag.mjs:190-191`, `verslag/verslag.mjs:199-203` |
| Een stemnotitie | `stem_notitie.id` is de uuid van de laptop | `stemnotitie/routes.mjs:46-52` |
| Een idee in Drive | `audio_id` direct na de upload; geen tweede upload | `idee/routes.mjs:89-93` |
| Beoordelen van een stemnotitie | De route loopt via de mutatielaag met `Idempotency-Key` | `server.mjs:1622`, `server.mjs:1634-1635`, `app.js:2104` |

## Audit

| Actie | Wanneer | Vindplaats |
|---|---|---|
| `document.opgeslagen` | Het verslag op de klantkaart | `verslag/verslag.mjs:162` |
| `projectstap.nieuw` (bron `verslag`) | Elke taak uit een verslag | `verslag/verslag.mjs:178` |
| `stem.ontvangen` | Een nieuwe stemnotitie | `stemnotitie/routes.mjs:53` |
| `stem.wacht` | Model onbereikbaar (alleen bij een nieuwe code) | `stemnotitie/routes.mjs:92` |
| `stem.fout` | Ongeldig antwoord of databasefout | `stemnotitie/routes.mjs:102`, `stemnotitie/routes.mjs:126` |
| `stem.gepubliceerd`, `stem.gemarkeerd`, `stem.review` | Na verwerken | `stemnotitie/routes.mjs:116-117` |
| `stem.wissen`, `stem.vrijgeven`, `stem.bewaren`, `stem.koppelen` | Beoordelen door de maker | `stemnotitie/routes.mjs:184` |
| `stem.gewist` (reden `termijn`) | Opruimen na 30 dagen | `stemnotitie/routes.mjs:149` |

Wispr-lezer en idee-recorder schrijven geen audit (`server.mjs:1454`; geen aanroep van `audit` in `wispr/lezer.mjs` of `idee/`).

## Privacy in log en database

- In het log alleen ids, codes en tellingen (`wispr/lezer.mjs:16`, `verslag/verslag.mjs:19`, `stemnotitie/routes.mjs:9`, `idee/routes.mjs:11`). De Wispr-tokens staan nooit in een log (`wispr/lezer.mjs:10`, `server.mjs:2278`).
- De ruwe tekst van een stemnotitie wordt na verwerken leeg (`stemnotitie/routes.mjs:114`); bij wissen ook de geheimen (`stemnotitie/routes.mjs:137`).
- `idee_opname` bevat nooit tekst (`migraties/971-idee.sql:9`); de foutuitvoer van het uitschrijfproces komt niet in het log (`idee/spraak.mjs:30`).
- De status van een gemarkeerde stemnotitie geeft geen klantnaam aan de laptop (`stemnotitie/routes.mjs:64`).
- Het verslag neemt nooit "### Eigen notities" over, ook niet als Wispr geen samenvatting gaf (`verslag/verslag.mjs:7-8`, `verslag/verslag.mjs:43`).

## Grenzen

Zie [flags en instellingen](flags-en-instellingen.md) voor de vaste grenzen uit de code.
