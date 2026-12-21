# Care: flags en instellingen

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `care.reis` | De momenten van de Care-reis echt klaarzetten | false | `migraties/1134-care-reis.sql:40`, `care/ronde.mjs:19`, `care/ronde.mjs:31` |
| `care.reis.schaduw` | Met `care.reis` uit alleen vastleggen welk moment er zou komen | true | `migraties/1134-care-reis.sql:41`, `care/ronde.mjs:31` |
| `care.rapport` | De rapportronde en de tekstronde | true | `migraties/1221-care-rapport.sql:42`, `care/rapport.mjs:29`, `care/rapport.mjs:411`, `care/rapport.mjs:436` |
| `care.mail` | Care-mails aan de klant via de relay; uit = schaduw | false | `migraties/1310-care-maand-en-mail.sql:40`, `care/rapport.mjs:30`, `care/rapport.mjs:484` |
| `care.mail.auto` | De klaar-mail bij goedkeuren vanzelf (alleen met `care.mail`) | false | `migraties/1311-care-mail-auto.sql:4`, `care/rapport.mjs:32`, `care/rapport.mjs:621` |
| `werk.schrijver` (module service) | Tickets van de reis en van het rapport worden alleen met deze flag gemaakt | niet in deze module | `werk/spiegel.mjs:22`, `care/ronde.mjs:87`, `care/rapport.mjs:395` |

De stand van de flags in productie is `[onbekend]`.

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Inbegrepen minuten | 0 tot 525600 | `care.mjs:79`, `migraties/023-care-contracten.sql:12` |
| Omschrijving | 2 tot 200 tekens | `care.mjs:76`, `migraties/023-care-contracten.sql:9` |
| Bedrag per periode | 1 tot 12 cijfers, hele centen | `care.mjs:78` |
| Start van een contract | de eerste van een maand | `care.mjs:80` |
| Contactnaam | hooguit 120 tekens | `care.mjs:88`, `migraties/1134-care-reis.sql:8` |
| Periodes per contract | hooguit 600 | `care.mjs:25` |
| Slot op het factuurvoorstel | `pg_advisory_xact_lock(4021, id)` | `care.mjs:236` |
| Omschrijving van een factuurregel | 500 tekens | `care.mjs:246`, `care.mjs:252` |
| Care-reis vooruit op de klantkaart | 90 dagen | `care.mjs:202` |
| Inhaal van de reis | 14 dagen; certificaat zolang niet verlopen | `care/reis.mjs:65-66` |
| Contracten in de ronde van de reis | tot 14 dagen na het einde | `care/ronde.mjs:27` |
| Momenten | achter de schermen +7 dagen, Neryx +14, certificaat -30, proef -15, kerst 1 november | `care/reis.mjs:42-56` |
| Start van de rondes | 07:00 Nederlandse tijd | `server.mjs:2177`, `server.mjs:2187` |
| Inhaal van de rapportronde | 30 dagen | `care/rapport.mjs:33` |
| Werkpunten in het rapport | 6 | `care/rapport.mjs:170` |
| Opgeloste meldingen | query 1000, lijst 60, inhoud 40 | `care/rapport.mjs:193`, `care/rapport.mjs:195`, `care/rapport.mjs:249` |
| Open meldingen | 60 | `care/rapport.mjs:198` |
| Rapporten in de lijst | 100 | `care/rapport.mjs:508` |
| Pogingen van het model | 3 | `care/rapport.mjs:442` |
| Deadline van het rapportticket | 7 dagen | `care/rapport.mjs:397` |
| PDF's in het geheugen | 5 per proces | `care/rapport.mjs:555` |
| Wachten op de commit van een mail | 120 keer 500 ms | `care/rapport.mjs:482` |
| Reden bij een mail | 120 tekens | `care/rapport.mjs:477` |
| Lengtes van de inhoud | per veld in `schoon` | `care/rapport.mjs:241-254` |
| Woordenlijsten | `CARE_TAAK`, `INTERN`, `VERBODEN` | `care/rapport.mjs:162`, `care/rapport.mjs:168`, `care/rapport.mjs:258-259` |
| Rapport per 1 of 3 maanden | beginwaarde 1 voor een nieuw contract | `migraties/1310-care-maand-en-mail.sql:9-10` |

## Wat de module op het toestel bewaart

Niets. Het scherm `/carerapport` houdt alleen in het geheugen bij of er iets niet bewaard is (`care/rapport-scherm.js:39-40`). De module heeft geen offline en geen wachtrij.
