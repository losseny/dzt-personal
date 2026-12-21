# Declaraties: regels en grenzen

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Sloten

- **Weekslot.** Een bon is alleen te maken, aan te passen, te koppelen of weg te halen als zijn week open is (`declaraties.mjs:61`, `declaraties.mjs:85`, `uren.mjs:39-44`). Na goedkeuren kan alleen een beoordelaar corrigeren (`hulp.mjs:82-83`).
- **Bundelslot.** Een bon in een bundelrij buiten de schaduw ligt vast: aanpassen, weghalen, koppelen, corrigeren, een besluit en ongedaan geven 409 (`declaraties/bundel.mjs:42-44`, `declaraties.mjs:62`, `declaraties.mjs:131`, `declaraties/bundel.mjs:228`). Een schaduwrij legt niets vast (`declaraties/bundel.mjs:43`).
- **Eigen bon.** Een medewerker ziet en wijzigt alleen zijn eigen bon; een bon van een ander geeft 404, niet 403 (`declaraties.mjs:60`, `declaraties.mjs:153`).
- **Eigenaar.** Bonnen: akkoord bestaat alleen voor de eigenaar, niet voor het agent-account; ieder ander krijgt 404 (`declaraties/bundel.mjs:210`).
- **Correctie.** Nooit de eigen bon; niet na export of op een factuur (`hulp.mjs:81`, `hulp.mjs:84-85`).
- **Gelijktijdig wijzigen.** Aanpassen en koppelen vragen `row_version` (`declaraties.mjs:96`, `declaraties.mjs:115`); weghalen niet (`declaraties.mjs:121-127`). De rij wordt met `FOR UPDATE` vergrendeld (`declaraties.mjs:59`, `declaraties/bundel.mjs:226`).
- **Per host.** Zie [declaraties.md](declaraties.md) onder Wie mag wat (`server.mjs:239`, `server.mjs:250`, `server.mjs:1550`).

## Audit

De module schrijft deze acties naar het logboek via `audit`:

| Actie | Details | Vindplaats |
|---|---|---|
| `declaratie.aangemaakt` | datum, soort, betaald, SHA van het bestand, `rit_id` | `declaraties.mjs:91` |
| `declaratie.gewijzigd` | soort, betaald, SHA van een nieuw bestand | `declaraties.mjs:109` |
| `declaratie.rit` | `rit_id` | `declaraties.mjs:118` |
| `declaratie.verwijderd` | geen | `declaraties.mjs:125` |
| `declaratie.gecorrigeerd` | reden, voor en na van bedrag, btw, betaald, project | `declaraties.mjs:138-139` |
| `instelling.bon_opslag` | `bp` | `declaraties.mjs:148` |
| `declaratie.akkoord_auto`, `declaratie.akkoord_wacht` | geen; zonder gebruiker | `declaraties/bundel.mjs:67` |
| `declaratie.akkoord_akkoord`, `declaratie.akkoord_afgewezen`, `declaratie.akkoord_ongedaan` | van en naar | `declaraties/bundel.mjs:232` |

De bundel en de dagmail schrijven niets in het logboek; de stand staat in `declaratie_bundel` en in het serverlog alleen tellingen (`declaraties/bundel.mjs:17`, `server.mjs:2012`). Het commando op de pc schrijft niets in het logboek (`declaraties/bundel.mjs:240-257`).

## Nooit twee keer

- De dagmail: de dag wordt vastgelegd voor het versturen (`declaraties/bundel.mjs:131-134`).
- De bundel: één rij per maand, ontvanger en deel (`migraties/1321-declaratie-akkoord.sql:23`); de claim `bezig` voor het versturen (`declaraties/bundel.mjs:185`); `bezig` en `onbekend` worden niet opnieuw geprobeerd (`declaraties/bundel.mjs:177`).
- Bonnen vanaf 17 november 2026 gaan niet meer mee in de salarisexport van de ritten (`ritten.mjs:159-161`) en tellen niet meer in de payroll-ronde (`payroll/payroll.mjs:15`).
- Een bon staat op hooguit één niet-vrijgegeven factuurregel (`migraties/025-bonnen-doorbelasten.sql:8`).
- Een Amex-afschrijving hangt aan hooguit één bon (`migraties/019-declaraties.sql:27`).
- Een concept met een `bron` bestaat maar één keer (`migraties/1270-reiskosten-buitenland.sql:13`).
- Idempotentie per verzoek: de schermen van Command en de Uren-app sturen een sleutel mee bij `POST /api/declaraties` (`app.js:1938`, `urenapp/urenapp.js:256`); het blad op de tab Reiskosten niet (`werk/scherm.js:3928`). De afhandeling in `server.mjs` is niet gelezen `[onbekend]`.

## Privacy en inhoud

- Het bonbestand gaat nooit mee in een lijst, alleen `heeft_bon` (`declaraties.mjs:79`, `declaraties/bundel.mjs:215`).
- De dagmail heeft geen omschrijving en geen bestand (`declaraties/bundel.mjs:135`, `declaraties/bundel.mjs:141`).
- De mail aan `vcsw` heeft geen klanten, projecten of omschrijvingen (`declaraties/bundel.mjs:89`).
- In de tabel en het log alleen ids, standen en korte codes (`declaraties/bundel.mjs:17`, `migraties/1321-declaratie-akkoord.sql:10-11`).
- Het bestand wordt op inhoud gekeurd: de eerste bytes moeten bij het opgegeven type passen (`declaraties.mjs:15`, `declaraties.mjs:32`).

## Vaste grenzen

Zie [flags en instellingen](flags-en-instellingen.md).
