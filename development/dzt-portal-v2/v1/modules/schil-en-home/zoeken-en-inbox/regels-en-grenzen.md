# Zoeken en inbox: regels en grenzen

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Zoeken

- **Alleen lezen.** De route schrijft niets en logt niets (`zoek/zoek.mjs:23`, `zoek/zoek.mjs:184-208`, `server.mjs:1079`).
- **Het recht staat op de server, in de query.** Het scherm filtert niets (`zoek/zoek.mjs:10`, `zoek/scherm.js:3`).
- **Nooit voor de agent, een partner, marketing of een klant** (`zoek/zoek.mjs:215`).
- **Privéonderdelen worden nooit doorzocht.** Groei, Fit, Financiën, Verbouwing en Offboarding staan niet in de bronnen (`zoek/zoek.mjs:19`, `zoek/toets.mjs:18-19`).
- **Nooit spam, prullenbak of een gewist bericht; een als privé gewogen gesprek alleen voor de eigenaar** (`zoek/zoek.mjs:141-149`).
- **Nooit een privénotitie van een ander of een verwijderde notitie; niets in het dossier dat uit zo'n notitie komt** (`zoek/zoek.mjs:119`, `zoek/zoek.mjs:125`).
- **Geen operator uit de invoer.** Alleen letters en cijfers komen in de zoekvraag (`zoek/zoek.mjs:66-68`).
- **Geen AI.** De kop noemt zoeken een regel en geen denk-taak (`zoek/zoek.mjs:3`).
- **Buiten Command alleen de teambronnen**, voor iedereen (`zoek/zoek.mjs:188`, `zoek/zoek.mjs:223`).
- **De resultaten komen niet in de kopie op het toestel** van Command (`zoek/scherm.js:6`).

## Inbox

- **Alleen de eigen regels.** Elke query van de routes heeft `gebruiker_id = ik.id` (`inbox/routes.mjs:18`, `30`, `47`, `52`, `58-59`, `65-66`).
- **Nooit voor de agent** (`inbox/routes.mjs:8`); een melding gaat nooit naar een agent of een klantaccount (`migraties/1222-mijn-gesprek.sql:22`).
- **Nooit aan jezelf** (`migraties/1222-mijn-gesprek.sql:22`).
- **Eén regel per gebeurtenis per persoon** (`migraties/1080-inbox.sql:16`, `migraties/1222-mijn-gesprek.sql:23`).
- **Geen inhoud in de regel.** Alleen de titel van het item en wie het deed; nooit de tekst van een opmerking, de reden van een teruggestuurde week, een reflectie of een antwoord (`migraties/1080-inbox.sql:4`, `migraties/1105-inbox-breed.sql:4`, `inbox/routes.mjs:14`). De toets controleert dit voor de triggers van deze module (`inbox/toets.mjs:255`).
- **De routes van de inbox wijzigen het werk zelf niet** (`inbox/routes.mjs:35`). Het scherm kan wel via routes van andere modules reageren, op naam zetten en een post akkoord geven ([ZOE-26](functionaliteiten/inbox/zoe-26-reageren-vanuit-een-melding.md), [ZOE-27](functionaliteiten/inbox/zoe-27-een-post-akkoord-geven-vanuit-het-belletje.md)).
- **Wegvegen laat `gelezen` ongemoeid**, zodat Ongedaan precies terugzet (`inbox/routes.mjs:34`).
- **Na 30 dagen gelezen of weg wordt een regel gewist**, bij de volgende keer dat de gebruiker iets op gelezen zet (`inbox/routes.mjs:66`).
- **Geen bon.** `/api/inbox` staat in `ZONDER_BON`: er komt geen rij in `command_receipt` en een POST vraagt geen `Idempotency-Key` (`server.mjs:1116`, `server.mjs:1137-1140`).
- **Geen AI.** De koppen van de migraties noemen de inbox een regel (`migraties/1080-inbox.sql:2`, `migraties/1105-inbox-breed.sql:2`).

## Eigen todo's

- **Privé per persoon.** Elke query heeft `gebruiker_id = ik.id`; ook de eigenaar ziet de todo's van een ander niet (`eigentodo/routes.mjs:3`, `eigentodo/routes.mjs:23`, `28`, `37`, `44`, `49`, `67`).
- **Alleen de eigen kring** (`eigentodo/routes.mjs:22`, `hulp.mjs:13-14`).
- **Niets gaat naar een model** (`eigentodo/routes.mjs:5`).
- **Hooguit 200 open todo's per persoon**, met één schrijver tegelijk per persoon (`eigentodo/routes.mjs:35-37`).
- **Naar een project alleen met `werk.gebruiken` en de flag `werk`**, niet bij een afgevinkte todo en niet in een afgerond project (`eigentodo/routes.mjs:55-61`).

## Audit

| Actie | Wanneer | Wat erin staat | Vindplaats |
|---|---|---|---|
| `eigentodo.project` | Een todo wordt een projecttaak | Het id van de projecttaak en het id van het project; nooit de tekst | `eigentodo/routes.mjs:68` |

Zoeken en de inbox schrijven geen regel in de audit (`zoek/zoek.mjs` en `inbox/routes.mjs` roepen `audit` niet aan). Toevoegen, wijzigen en weghalen van een todo ook niet (`eigentodo/routes.mjs:32-51`).

## Idempotentie

- Een melding is idempotent door de sleutel (`ON CONFLICT DO NOTHING`, `migraties/1222-mijn-gesprek.sql:23`).
- Op gelezen zetten, wegvegen en terugzetten hebben een voorwaarde in de update (`gelezen IS NULL`, `weg IS NULL`, `weg IS NOT NULL`), zodat herhalen niets verandert; een herhaald `weg` of `terug` geeft 404 (`inbox/routes.mjs:58-60`, `inbox/routes.mjs:65`).
- De routes van de eigen todo's lopen door de mutatielaag met een `Idempotency-Key` voor een POST (`server.mjs:1138-1166`).
