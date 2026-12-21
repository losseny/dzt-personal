# Offertes: regels en harde grenzen

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module nooit doet

- **Niets versturen.** Het portaal mailt geen offerte; verstuurd is een status die de gebruiker zet, of die de Gmail-controle zet als precies
  deze PDF in Verzonden staat (`sales.mjs:8`, `sales.mjs:351-357`, `offertestatus.js:10`). Het concept in Gmail zet de server klaar, versturen
  doet de gebruiker (`sales.mjs:1209`). Ook het offerteconcept uit de mail stuurt niets (`offerte-uit-mail.mjs:14`).
- **Geen inkoop in de PDF.** Inkoopbedragen in vier schrijfwijzen en de leveranciers gaan op de verbodenlijst; de controle van de kit faalt als
  ze in de PDF staan (`sales.mjs:71-75`, `sales.mjs:929-933`, `offertekit/kit/verify.py:78-85`). De calculatie staat nooit in de PDF of de
  snapshot (`sales.mjs:181-186`, `migraties/012-offerte-calculatie.sql:1-2`). Waarschuwingen noemen geen inkoop of leverancier
  (`producten.mjs:71`).
- **Een import overschrijven.** Bij een import is de PDF leidend: wijzigen, PDF maken en nieuwe versie geven 409 (`sales.mjs:212`,
  `sales.mjs:983`, `sales.mjs:1081`, `sales.mjs:279`); een import wordt nooit een offertedossier en maakt nooit een klant aan
  (`sales.mjs:439-440`, `sales.mjs:466`).
- **Een vaste versie wijzigen.** Na uitgifte verandert alleen de status één keer met bewijs; de database weigert elke andere wijziging en een
  wissing buiten de twee functies (`migraties/1013-termijnen-en-verwijderen.sql:25-39`).
- **Een prijs overschrijven.** `product_prijs` en `prijsregel_historie` zijn alleen toevoegen (`migraties/013-producten.sql:29`,
  `migraties/1586-productdatabase.sql:52`); een leverancier of contact wordt nooit gewist, alleen uitgezet (`migraties/1587-leveranciers.sql:2-4`).
- **Een oude offerteprijs als anker.** Volgens het commentaar rekent de prijs altijd uit de catalogus of de inkoop (`sales.mjs:63-69`).

## Wat de module altijd afdwingt

- **Volgorde van de status:** concept → verstuurd → akkoord, afgewezen of vervallen; een nieuwe versie van verstuurd, afgewezen of vervallen;
  geen nieuwe versie na akkoord (`sales.mjs:257-285`).
- **Verstuurd alleen met een actuele PDF en een groene controle** (behalve een import) (`sales.mjs:258-260`); hetzelfde voor klaarzetten in
  Gmail (`sales.mjs:1214-1216`).
- **Akkoord alleen door de eigenaar** en met bewijs (`sales.mjs:243`, `sales.mjs:269`).
- **Optimistische vergrendeling:** `row_version` bij wijzigen, vervangen en de koppeling (`sales.mjs:981-984`, `sales.mjs:459`,
  `sales.mjs:1168-1171`); `FOR UPDATE` op de offerte bij elke wijziging (`sales.mjs:216`).
- **Volgnummer zonder dubbelen:** `LOCK TABLE offerte` bij een nieuwe offerte en bij een import met een vrij OF-nummer (`sales.mjs:423`,
  `sales.mjs:807`); hetzelfde voor de dertig lessen (`sales.mjs:1186`).
- **Geldslot:** inkoop, marge, leveranciers, verbodenlijst, review en prijsregels alleen met `tarief.*`; die rechten houdt alleen het account
  van de eigenaar (`sales.mjs:692-698`, `producten.mjs:266-269`, `server.mjs:322`, `server.mjs:524`).
- **Eén PDF tegelijk** en na 150 seconden gestopt (`sales.mjs:145-158`).
- **Eén klaarstaand Gmail-concept per offerte** (`migraties/014-offerte-mail.sql:22`, `sales.mjs:1219-1223`).
- **Eén factuur per offerte per termijn** (`migraties/1013-termijnen-en-verwijderen.sql:20-21`).
- **Idempotentie:** de schermen sturen een Idempotency-Key bij wijzigingen (`sales/sales.js:12-13`, `sales/schermen.js:522`); het
  offertevoorbeeld staat in `ZONDER_BON`, zodat de gelezen klantgegevens niet in `command_receipt` komen (`server.mjs:1114-1116`).
- **Geen tekst uit een PDF in een log:** `offerte_lees.py` schrijft bij een fout niets, ook niet op stderr (`offerte_lees.py:8-9`,
  `offerte_lees.py:204-205`); de ronde uit de mail logt alleen ids en codes (`offerte-uit-mail.mjs:14`, `server.mjs:1952`).
- **Invoer naar HTML altijd ge-escaped** (`sales.mjs:52-54`, `offerte-hoofdstuk.mjs:10`); in de schermen alleen `h()` met tekst
  (`sales/sales.js:5`).

## Audit-acties

`offerte.aangemaakt`, `offerte.opgesteld`, `offerte.gewijzigd`, `offerte.tekening_toegevoegd`, `offerte.tekening_weg`, `offerte.bewerkbaar`,
`offerte.pdf_gemaakt`, `offerte.verstuurd`, `offerte.akkoord`, `offerte.afgewezen`, `offerte.vervallen`, `offerte.nieuwe_versie`,
`offerte.terug_naar_concept` (`sales.mjs:344`), `offerte.verstuurd_gezien`, `offerte.geimporteerd`, `offerte.koppeling`, `offerte.verwijderd`,
`offerte.import_verwijderd`, `offerte.schema`, `offerte.les`, `offerte.les_weg`, `offerte.ter_review`, `offerte.review_af`,
`offerte.mailconcept`, `project.hergebruikt`, `project.aangemaakt`, `factuur.concept` (`termijnen.mjs:92`), `product.aangemaakt`,
`product.gewijzigd`, `product.prijs`, `product.media`, `productrol.aangemaakt`, `productrol.gewijzigd`, `prijsregel.aangemaakt`,
`prijsregel.gewijzigd`, `leverancier.aangemaakt`, `leverancier.gewijzigd`, `leverancier.contact`, `leverancier.contact_gewijzigd`,
`offerte.versies_samengevoegd` (beheerscript, `scripts/offerte-versie-samenvoegen.mjs:42`; als actor de eerste actieve admin,
`scripts/offerte-versie-samenvoegen.mjs:30`). De vindplaats
staat bij de functionaliteit. Bij een verwijderde offerte blijven alleen klant en versie in de audit (`sales.mjs:865`).

## Privacy

- Een eindklant blijft intern in de offerte; het scherm stelt zijn adres nooit voor als ontvanger (`sales/schermen.js:2146-2149`,
  `sales/schermen.js:548`).
- In `offerte_mail` staat nooit de tekst van de mail (`migraties/014-offerte-mail.sql:3`).
- Namen en gegevens die hard in de code staan: zie [knelpunten](knelpunten.md), punt 2.
