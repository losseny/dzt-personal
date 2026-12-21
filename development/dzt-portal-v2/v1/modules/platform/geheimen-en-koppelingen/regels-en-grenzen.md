# Geheimen en koppelingen: regels en grenzen

**Module:** [Geheimen en koppelingen](geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## De store

- Een geheim staat nooit op een opdrachtregel: de waarde gaat via stdin naar PowerShell en komt via stdout terug (`geheimen.mjs:3`, `geheimen.mjs:34`).
- Geen functie van de store schrijft een waarde naar een log of melding; `zetGeheim` geeft alleen de lengte terug (`geheimen.mjs:4`, `geheimen.mjs:51`). De uitvoer op stderr van PowerShell wordt weggegooid (`geheimen.mjs:30`).
- Een naam is altijd `uren-` plus kleine letters, cijfers en streepjes, hooguit 64 tekens in totaal; een andere naam gooit een fout (`geheimen.mjs:17-21`).
- Schrijven gaat via een tijdelijk bestand en hernoemen (`geheimen.mjs:46-49`).
- Een hangende PowerShell wordt na 30.000 ms gestopt en telt als mislukt (`geheimen.mjs:26-27`, `geheimen.mjs:32`).
- De store werkt alleen op Windows met `powershell.exe` (`geheimen.mjs:10`, `geheimen.mjs:27`).
- Verwijderen gebeurt alleen door een aanroep van `verwijderGeheim`; de store ruimt zelf niets op (`geheimen.mjs:81-88`).

## De koppeling

- Alle drie de routes van de koppeling eisen `koppeling.beheer` (`koppeling.mjs:88`, `koppeling.mjs:93`, `koppeling.mjs:128`, `koppeling.mjs:143`).
- Een naam is geen sleutel: automatisch koppelen gebeurt alleen als de genormaliseerde naam aan beide kanten precies één keer voorkomt (`koppeling.mjs:9-10`, `koppeling.mjs:77-85`).
- Een extern object hoort bij hooguit één intern object en andersom, per bron (`migraties/006-koppelingen-en-flags.sql:23-24`). Een botsing geeft 409 `bestaat al` (`server.mjs:1648`).
- Een bestaande koppeling wordt bij opnieuw lezen niet overschreven (`koppeling.mjs:111-115`).
- `leesNotionBron` geeft nooit een half resultaat: bij een fout gooit zij (`koppeling.mjs:41`, `koppeling.mjs:57-62`).
- De module schrijft niet naar Notion: de enige aanvraag is de leesvraag `query` (`koppeling.mjs:48`).

## Audit

De module schrijft drie acties via `audit` (`hulp.mjs:18-20`):

| Actie | Wanneer | Details | Vindplaats |
|---|---|---|---|
| `koppeling.notion_gelezen` | na lezen en automatisch koppelen | de tellingen per type | `koppeling.mjs:122` |
| `koppeling.gemaakt` | bij koppelen met de hand | het externe id | `koppeling.mjs:155` |
| `koppeling.verwijderd` | bij ontkoppelen | `notion: null` | `koppeling.mjs:155` |

De store en `drive.mjs` schrijven geen audit.

## Idempotentie

Het scherm stuurt bij elke wijzigende aanvraag een nieuwe sleutel mee (`app.js:3036`, `app.js:3041`). De afhandeling van die sleutel zit in de mutatielaag van `server.mjs` (module server; `server.mjs:6`, `server.mjs:1138`) en is hier niet beschreven.

## Drive

- De standaardscope is `drive.file` (`drive.mjs:21`); een script kan een andere scope meegeven (`drive.mjs:27`).
- Een fout van Drive bevat alleen de status en een korte foutreden van letters en onderstrepingstekens, niet de tekst van het antwoord (`drive.mjs:84-86`).
- Lezen en `PATCH` worden bij 429 of een status vanaf 500 twee keer herhaald; een `POST` niet (`drive.mjs:78-83`).
- Opruimen zet een bestand in de prullenbak van Drive met `trashed: true`; de code heeft geen aanroep die een bestand definitief verwijdert (`drive.mjs:174`, `drive.mjs:183`).
- Opruimen raakt alleen bestanden waarvan de naam op het patroon `EIGEN` of `CODE` past (`drive.mjs:149`, `drive.mjs:153`, `drive.mjs:188`, `drive.mjs:191`).

## De sleutelscripts

- Een script bewaart pas na een geslaagde proef bij de dienst, voor zover het een proef heeft: Harvest (`sleutel-harvest.mjs:19-22`), Notion lezen (`sleutel-notion.mjs:19-27`), Notion schrijven (`sleutel-notion-schrijven.mjs:20-21`), OpenAI (`sleutel-openai.mjs:12-14`), Google Routes (`sleutel-routes.mjs:19-20`). De Drive-scripts bewaren na een geslaagde aanmelding (`drive.mjs:53-54`). `sleutel-backup.mjs` heeft geen proef.
- De drie Drive-scripts met een eigen scope gebruiken de OAuth-client uit het geheim `google-drive` en stoppen als dat ontbreekt (`sleutel-drive-lezen.mjs:8-9`, `sleutel-drive-amex.mjs:9-10`, `sleutel-drive-docmap.mjs:8-9`).
