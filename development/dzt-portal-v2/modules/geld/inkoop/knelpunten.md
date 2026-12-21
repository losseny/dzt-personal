# Inkoop: knelpunten

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

1. **Twee bronnen voor dezelfde factuur.** De weging legt vast in de schaduw (`inkoop/inkoop.mjs:96`), de labelronde zichtbaar
   (`inkoop/inkoop.mjs:147-151`). Een rij uit de weging wordt alleen overgenomen als het lokale gesprek gevonden wordt in de mailbox van
   de eigenaar (`inkoop/inkoop.mjs:143-146`). Terugvullen op `aan` maakt wel zichtbare rijen uit de weging (`inkoop/inkoop.mjs:232`),
   zodat dezelfde factuur twee rijen kan krijgen als het gesprek niet te koppelen is `[onbekend]` of dat voorkomt.
2. **De bijlage alleen voor rijen uit de weging.** Een rij die de labelronde maakt, krijgt geen `bijlagen` en geen `bericht_id`
   (`inkoop/inkoop.mjs:148-150`); de knop Bijlage werkt alleen via `bericht_id` (`inkoop/inkoop.mjs:419-421`). Het scherm toont dan
   alleen de knop Mail naar Gmail (`sales/schermen.js:1747-1748`).
3. **Twee Gmail-koppelingen.** Lezen van het label, de kopregels en de PDF gaat via `gmail.mjs` (`labelGmail`); de bijlage en de labels
   verplaatsen via DZT Mail (`mailGmail`), die daarvoor `config.enabled` volgens `mail.gmail` zet (`server.mjs:944`,
   `inkoop/exact.mjs:148`). Werkt één van de twee niet, dan werkt een deel van de module niet.
4. **Label weg is betaald.** Elk gesprek dat het label kwijt is, gaat op Betaald met de datum van de ronde, ook als het label om een
   andere reden weg is (`inkoop/inkoop.mjs:154-158`). Het vangnet geldt pas bij drie of meer open rijen (`inkoop/inkoop.mjs:125`); bij
   één of twee open rijen en een lege lijst gaan die op Betaald. Een schaduwrij gaat ook op Betaald (`inkoop/inkoop.mjs:157-158`).
5. **De batch onthoudt eerdere bestanden in de audit.** Of een factuur al in een betaalbestand zat, zoekt de route in `audit_event`
   (`inkoop/inkoop.mjs:353-354`). Er is geen eigen kolom of tabel voor.
6. **De lijst kapt af op 500.** `leesRijen` geeft hooguit 500 rijen (`inkoop/inkoop.mjs:34`); de tegels en totalen in het scherm rekenen
   alleen over wat terugkomt (`sales/schermen.js:1704-1706`). Een batch kan een id kiezen dat buiten die 500 valt niet via het scherm.
7. **Geen versiecontrole bij IBAN bevestigen en project kiezen.** Beide schrijven zonder `row_version` (`inkoop/inkoop.mjs:311-319`,
   `inkoop/inkoop.mjs:264-275`). Bevestigen neemt het IBAN dat op dat moment op de rij staat.
8. **De dubbelcontrole telt ook betaalde rijen.** Een tweede rij met hetzelfde nummer en dezelfde sleutel blijft `dubbel`, ook als de
   eerste al betaald is (`inkoop/inkoop.mjs:30-31`); hij kan dan niet in een batch (`inkoop/batch.mjs:38`).
9. **De leverancier hangt aan naam en domein.** `LEV` is de naam uit het From-veld plus het domein (`inkoop/inkoop.mjs:21`); een andere
   weergavenaam van dezelfde afzender vraagt opnieuw bevestigen van het IBAN (`inkoop/inkoop.mjs:20`).
10. **Entiteit zonder werking in de batch.** De kolom `entiteit` en de keuze "Op naam van" bestaan (`migraties/1234-inkoop-betalen.sql:13`,
    `sales/schermen.js:1654`), maar elke batch gaat van de eerste entiteit (`inkoop/inkoop.mjs:344`). Financiën telt alleen de eerste
    entiteit als te betalen (`financien/routes.mjs:108`); het scherm Inkoop telt beide (`sales/schermen.js:1704`).
11. **Namen en waarden in de code.** Vaste tenaamstellingen per leveranciersdomein (`inkoop/pdf.mjs:9-14`), de namen van de twee eigen
    bedrijven (`inkoop/batch.mjs:7`, `sales/schermen.js:1569`, `inkoop/pdf.mjs:120-121`), een leveranciersnaam in een commentaar
    (`inkoop/pdf.mjs:84`), de BIC van één bank (`inkoop/batch.mjs:84`), een lijst banken in het scherm (`sales/schermen.js:1591-1592`),
    de twee labelnamen (`inkoop/exact.mjs:22`, `mail/notion-todo.mjs:28`) en het e-mailadres van de eigenaar (`server.mjs:316`);
    in de toets e-mailadressen en namen (`inkoop/toets.mjs:9-10`, `inkoop/toets.mjs:62`). Namen niet overgenomen.
12. **De IBAN-controle staat twee keer.** Op de server `ibanGeldig` met `{10,30}` tekens na de controlecijfers (`inkoop/batch.mjs:14`),
    in het scherm `ibanMod97` met `{11,30}` (`sales/schermen.js:1596`). Het scherm is alleen weergave (`sales/schermen.js:1589`).
13. **Onbekend blijft onbekend.** Een Exact-mail met de stand `onbekend` gaat nooit opnieuw (`inkoop/exact.mjs:10`,
    `migraties/1314-inkoop-exact.sql:20`); het scherm toont "Exact onzeker" (`sales/schermen.js:1636`). Er is geen route om dat te
    herstellen `[gecontroleerd]` (`inkoop/inkoop.mjs:242-434`).
14. **Verkoop staat in Inkoop.** `verkoopRonde` voor verkoopfacturen en Harvest staat in `inkoop/exact.mjs:164-227` en draait als
    laatste in de taak `inkoop-exact`, zonder eigen `try` (`server.mjs:1972-1983`). Gooit `exactRonde` of `labelVerplaatsRonde`, dan
    komt verkoop in die tik niet aan de beurt.
15. **Het scherm staat in een bestand van een andere module.** Inkoop staat in `sales/schermen.js` (`sales/schermen.js:1564-1826`),
    tussen offertes, facturen en geld.
16. **De labelronde wacht drie dagen.** De ronde loopt eens per drie dagen, gemeten vanaf `inkoop_label`.`laatste`
    (`inkoop/inkoop.mjs:101`, `inkoop/inkoop.mjs:116-117`); de timer tikt elk uur omdat een timer van drie dagen bij elke herstart
    terugspringt (`server.mjs:1963-1964`). Zonder Nu verversen komt een nieuw gelabelde factuur pas bij de volgende ronde in de lijst.
