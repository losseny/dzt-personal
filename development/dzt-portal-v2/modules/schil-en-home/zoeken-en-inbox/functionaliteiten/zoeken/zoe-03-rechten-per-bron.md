# ZOE-03 Rechten per bron

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem bepaalt per zoekopdracht welke bronnen de gebruiker mag doorzoeken. Het recht staat in dezelfde query als de zoekvraag; het scherm filtert niets (`zoek/zoek.mjs:7`, `zoek/zoek.mjs:10`, `zoek/scherm.js:3`).
- **Stand in v1:** aan. Projecttaken en tickets vragen de flag `werk`; de kennisbank vraagt de flags `learning` en `learning.kennis` (`zoek/zoek.mjs:171`, `zoek/zoek.mjs:177-179`). Beginwaarden: `werk` uit (`migraties/1020-werk.sql:135`), `learning` uit (`migraties/961-learning.sql:189`), `learning.kennis` aan (`migraties/1008-kennisbank.sql:21`).
- **Wie:** zie de tabel onder Regels.
- **Schermen:** geen scherm (onderdeel van de route).
- **Routes, functie of taak:** `rechten(db, ik, eigenaar, team)` (`zoek/zoek.mjs:170-181`) en het veld `mag` van elke bron in `BRONNEN` (`zoek/zoek.mjs:77-166`). Deel van `GET /api/zoek`.
- **Regels:**
  - De route zelf weigert de agent en de rollen `partner`, `marketing` en `klant` met 404 (`zoek/zoek.mjs:215`).
  - `kantoor` = de rol is niet `stagiair` (`zoek/zoek.mjs:174`).
  - `eigenaar` = het recht `cc.eigenaar` en het e-mailadres van het account is dat van de eigenaar uit de instelling van de server (`zoek/zoek.mjs:175`, `server.mjs:1080`).
  - `notities` = het recht `notitie.schrijven` (`zoek/zoek.mjs:176`).
  - `werk` = de flag `werk` aan en het recht `werk.gebruiken` of `werk.eigen`; `werkAlles` = het recht `werk.gebruiken` (`zoek/zoek.mjs:177-178`).
  - `kennis` = de flags `learning` en `learning.kennis` aan (`zoek/zoek.mjs:179`).

  | Bron | Voorwaarde | Extra beperking in de query | Vindplaats |
  |---|---|---|---|
  | `klanten` | `kantoor` | geen | `zoek/zoek.mjs:78` |
  | `projecten` | `kantoor` | geen | `zoek/zoek.mjs:83` |
  | `projecttaken` | `werk` | zonder `werkAlles` alleen taken op de eigen naam en geen treffers via project of klant | `zoek/zoek.mjs:92-103` |
  | `tickets` | `werk` | zonder `werkAlles` alleen items op de eigen naam en geen treffers via klant of project | `zoek/zoek.mjs:104-114` |
  | `notities` | `kantoor` en `notities` | een privénotitie alleen voor de maker; nooit een verwijderde notitie | `zoek/zoek.mjs:115-120` |
  | `dossier` | `eigenaar` en `notities` | niet de stand `nee`; niets uit een privé- of verwijderde notitie | `zoek/zoek.mjs:121-126` |
  | `offertes` | `kantoor` en `offerte.lezen` | geen | `zoek/zoek.mjs:127` |
  | `facturen` | `kantoor` en `factuur.lezen` | geen | `zoek/zoek.mjs:131` |
  | `mail` | `kantoor` en `mail.gebruiken` | alleen gesprekken in een mailbox waarvoor het account een rij in `mailbox_grants` heeft; nooit een gewist bericht, een concept of een bericht met het label `SPAM` of `TRASH`; een als privé gewogen gesprek alleen voor de eigenaar | `zoek/zoek.mjs:138-150` |
  | `concepten` | `kantoor` en `mail.gebruiken` | alleen eigen concepten met de stand `draft`, in een mailbox waar het account de rol `editor` heeft | `zoek/zoek.mjs:151-157` |
  | `kennis` | `kennis` | geen; ook de stagiair | `zoek/zoek.mjs:158` |
  | `rapporten` | `kantoor` | een vertrouwelijk document alleen voor de eigenaar of de leider van het project (`magZichtSql`) | `zoek/zoek.mjs:161-165`, `klanten/documenten.mjs:45` |

  - Groei, Fit, Financiën, Verbouwing en Offboarding staan niet in `BRONNEN` (`zoek/zoek.mjs:19`); de toets bewaakt dat (`zoek/toets.mjs:18-19`).
  - De server heeft daarnaast sloten per rol en host; `zoek` staat in de lijst van de stagiair (`server.mjs:327`), van Service en Projecten (`server.mjs:250`) en van het portaal (`server.mjs:267`). Hoe die sloten werken, hoort bij de module server.
- **Gegevens:** leest `feature_flag`; de rechten komen uit `ik.permissies` (`hulp.mjs:11`).
- **Toets:** `zoek/toets.mjs` (regels 93-96, 127-129, 145-169).
- **Zekerheid:** `[gecontroleerd]`. De sloten in `server.mjs` zijn alleen op de naam `zoek` nagelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rechten` | `zoek/zoek.mjs:170` |
| `BRONNEN[].mag` | `zoek/zoek.mjs:78-161` |
| Poort van de route | `zoek/zoek.mjs:215` |
| `magZichtSql` | `klanten/documenten.mjs:45` |
| `WERK_VLAG`, `KENNIS_VLAG` | `werk/spiegel.mjs:19`, `learning/kennis.mjs:20` |
