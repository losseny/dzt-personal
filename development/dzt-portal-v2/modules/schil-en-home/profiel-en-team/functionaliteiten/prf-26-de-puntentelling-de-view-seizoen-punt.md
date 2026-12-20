# PRF-26 De puntentelling: de view seizoen_punt

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de punten worden niet opgeslagen maar bij elke vraag afgeleid uit wat er al in de database staat: gesloten tickets, afgeronde projecttaken, ingediende weken, uren, Learning, de stagepool en de check-in van de week.
- **Stand in v1:** aan; de view is voor het laatst opnieuw gemaakt in `migraties/1223-checkin.sql:20-61`. `[gecontroleerd]`.
- **Wie:** geen eigen toegang; de view wordt gelezen door PRF-25 en PRF-30.
- **Schermen:** geen scherm; de uitleg staat op `#seizoen` in Werk (`werk/scherm.js:4842-4844`).
- **Routes, functie of taak:** geen route; de view `seizoen_punt` (`migraties/1223-checkin.sql:20-61`; eerdere versies in `migraties/1086-seizoen.sql:29-59`, `migraties/1110-seizoen-learning.sql:4-35`, `migraties/1137-stagepool.sql` en `migraties/1151-projectstap-enige-taak.sql`); de trigger `werkitem_klaar_op` (`migraties/1086-seizoen.sql:12-18`).
- **Regels:** Ticket: status `klaar`, met een eigenaar, minstens 7 dagen dicht; 5, 10, 20 of 40 punten voor laag, midden, hoog of expert; zonder moeilijkheid telt het als midden (`migraties/1223-checkin.sql:22-25`). Een taak uit Linear telt niet als ticket wanneer zijn projecttaak al telt (`migraties/1223-checkin.sql:26-27`). Zelf gemaakt en binnen een uur dicht telt niet (`migraties/1223-checkin.sql:28`). Projecttaak: 5 punten voor wie hem afvinkte, als de taak van hem of van niemand was (`migraties/1223-checkin.sql:31-32`). Week op tijd: 20 punten als de week is ingediend voor maandag 12:00 na die week en er op vijf verschillende dagen van maandag tot en met vrijdag uren staan; een feestdag telt daarbij als werkdag (`migraties/1223-checkin.sql:34-39`). Uren dezelfde dag: 2 punten per werkdag waarop een uur is aangemaakt op de dag zelf (`migraties/1223-checkin.sql:42-44`). Learning: een gelezen leertekst 3, een goedgekeurde opdracht 10, een goedgekeurde extra opdracht 5 (`migraties/1223-checkin.sql:48-53`). Stagepool: 1 punt voor de aanvrager als een ander het oppakte en het 7 dagen klaar bleef (`migraties/1223-checkin.sql:57-58`). Check-in van de week: 5 punten per rij in `feedback` met soort `week` (`migraties/1223-checkin.sql:61`). `klaar_op` wordt door een trigger gezet als de status `klaar` wordt en gewist als het item weer open gaat, zodat de punten dan vervallen (`migraties/1086-seizoen.sql:12-18`). De tabel `PUNTEN` die het scherm toont staat los van de view in `seizoen/routes.mjs:12-14`; de stagepool staat daar niet in.
- **Gegevens:** leest `werkitem`, `projectstap`, `uur_week`, `uur`, `learning.stuk`, `learning.inlevering`, `learning.extra`, `feedback`.
- **Toets:** `seizoen/toets.mjs:26-76`.
- **Zekerheid:** `[gecontroleerd]`; de versies van de view in `migraties/1137-stagepool.sql` en `migraties/1151-projectstap-enige-taak.sql` zijn niet gelezen, alleen de laatste versie.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| view `seizoen_punt` (laatste versie) | `migraties/1223-checkin.sql:20` |
| trigger `werkitem_klaar_op`, kolommen `klaar_op`, `moeilijkheid`, `moeilijkheid_door` | `migraties/1086-seizoen.sql:12`, `migraties/1086-seizoen.sql:7-9` |
| `PUNTEN` | `seizoen/routes.mjs:12` |
