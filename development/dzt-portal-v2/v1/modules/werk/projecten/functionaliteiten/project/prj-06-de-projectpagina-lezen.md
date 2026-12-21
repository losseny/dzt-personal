# PRJ-06 De projectpagina lezen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de pagina van één project: kop met klant, naam, standregel en stand; soort, leider, uitvoering, uitvoerder, huidige fase, documentatie en uren; de taken per fase (fases standaard ingeklapt) en Zonder fase; voorstellen van de AI; Waiting for; Bestellijst en Open vragen; Mensen en uren; offertes zonder bedragen of (met rechten) Geld; mail (alleen de eigenaar); het logboek; bestanden; documenten en links. Daarnaast toont de pagina blokken van andere modules (zie [koppelingen](../../koppelingen.md)).
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:175`, `werk/projecten.mjs:179`).
- **Wie:** `werk.gebruiken`, of een partner op een project waaraan hij gekoppeld is (`toegangProject`, `werk/projecten.mjs:177-181`). Per onderdeel verschillen de rechten:
  - Geld (offertes met nettobedrag en facturen): `offerte.lezen` en `factuur.lezen` en op het portaal alleen de eigenaar (`werk/projecten.mjs:366-375`).
  - Offertes zonder bedrag: het team, geen partner (`werk/projecten.mjs:355-357`).
  - Mail bij het project: alleen de eigenaar, nooit privé, hooguit 30 gesprekken (`werk/projecten.mjs:405-413`).
  - Het logboek: niet voor een partner; regels met `alleen_eigenaar` alleen voor de eigenaar (`werk/projecten.mjs:401-404`).
  - Samenvoegbare projecten: alleen de eigenaar (`werk/projecten.mjs:390-391`); partners om te koppelen: `werk.beheren` (`werk/projecten.mjs:392-393`).
  - Klantaccounts voor Mijn DZT: het team met de vlag `klantportaal` (`werk/projecten.mjs:430-433`).
  - Een partner krijgt geen support, voorstellen, bestellijst, vragen, uren, geld, Notion-link of Drive-map (`werk/projecten.mjs:449-450`).
- **Schermen:** Werk, `#project/<id>`, functie `project` (`werk/scherm.js:2109-2287`). `#project/<id>/<taak>` opent meteen die taak met Mijn werk als terugweg (`werk/scherm.js:2110-2124`). Zelfde schil op `service.`, `projecten.` en het portaal (`server.mjs:245-249`).
- **Routes, functie of taak:** `GET /api/werkprojecten/:id` (`werk/projecten.mjs:336-451`).
- **Regels:**
  - De lijst taken: per taak status, wie, datum, prioriteit, tags, bespreken, wacht-tekst, het aantal opmerkingen en (niet voor een partner) de uren op die taak (`werk/projecten.mjs:347-351`); waarop een taak wacht uit `projectstap_relatie` (`werk/projecten.mjs:360`).
  - De taken uit Linear (werkitem soort taak) worden niet meer getoond; `taken` is een lege lijst (`werk/projecten.mjs:361`).
  - Het log toont de laatste 60 regels zonder `weg` (`werk/projecten.mjs:402-404`); afspraken uit het klantdossier alleen uit een notitie die niet privé is en nog bestaat, hooguit 60 (`werk/projecten.mjs:423-429`).
  - Rapporten volgen het zicht (`magZichtSql`, `werk/projecten.mjs:417-420`).
  - `mag_wachten`: de leider van het project of de eigenaar (`werk/projecten.mjs:380`); `mag_delen`: de eigenaar of de leider van een lopend project (`werk/projecten.mjs:434`).
- **Gegevens:** leest `project`, `klant`, `gebruiker`, `projectfase`, `werkitem`, `projectstap`, `projectstap_relatie`, `projectstap_opmerking`, `projectstap_uur`, `uur`, `externe_ref`, `kennis_item`, `projectvoorstel`, `audit_event`, `offerte`, `factuur`, `project_partner`, `projectdoc`, `apparaat`, `project_log`, `mail_thread_projects`, `mail_threads`, `mail_weging`, `mail_koppelregel`, `mail_messages`, `documenten`, `klant_document`, `oplevering`, `dossier_item`, `notitie`, `klant_toegang`, `project_auto`, `licentie`.
- **Toets:** `werk/toets.mjs:443`; `werk/toets-projectauto.mjs:70`; `werk/toets-partner.mjs`.
- **Zekerheid:** `[gecontroleerd]` voor de route en het scherm; welke blokken van andere modules hun gegevens hoe tonen, is daar beschreven.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkprojecten/:id'`, `toegangProject` | `werk/projecten.mjs:336`, `werk/projecten.mjs:177` |
| `project()`, `faseKaart`, `zij` | `werk/scherm.js:2109`, `werk/scherm.js:2152`, `werk/scherm.js:2255` |
