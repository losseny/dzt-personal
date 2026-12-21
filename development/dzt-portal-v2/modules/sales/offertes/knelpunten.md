# Offertes: knelpunten

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

1. **Vier kaarten staan achter een `//`.** Op `sales/schermen.js:961` staat na `mailKaart(o, doe),` een regelcommentaar waarin ook
   `dossierKaart`, `betaalKaart`, `controle` en `versies` staan. Het detail toont daardoor het offertedossier, het betalingsschema (met de
   enige knop voor `POST /api/offertes/:id/schema`), de regels van de kitcontrole en de lijst van uitgegeven versies niet. Het dossier wordt
   wel opgehaald (`sales/schermen.js:729`). Of dit bewust is `[onbekend]`; de toetsen zien het niet (zie [toetsen](toetsen.md)).
2. **Namen en gegevens in de code** (namen niet overgenomen). Het e-mailadres van de eigenaar staat los in `sales.mjs:57` (bewust gelijk aan
   `server.mjs:316`), samen met een telefoonnummer in de PDF-spec (`sales.mjs:128`) en in `app.js:3124`, `app.js:132`; adres, e-mail en
   telefoon in `offertekit/kit/common.py:10-13`; een standaard "onze referentie" met naam en e-mail in `migraties/001-basis.sql:125-126`;
   een Windows-pad met een gebruikersnaam als standaard voor Python (`sales.mjs:35`, `producten.mjs:13`); klantnamen of klantcodes in
   commentaar (`offerte_pdf.py:89`, `offerte-regels.mjs:70`, `offertekit/kit/build.py:4`, `sales.mjs:1066`,
   `migraties/1280-offerte-kans-koppelen.sql:28`, `migraties/1294-offerte-hoofdstukken.sql:1`, offertenummers in
   `scripts/offerte-versie-samenvoegen.mjs:3`); leveranciers met contactpersonen en adressen
   in `migraties/1587-leveranciers.sql:37` en verder; voorbeeldnamen in placeholders (`app.js:2754`, `app.js:2759`); taaknamen bij akkoord
   (`sales.mjs:308`). Een andere naam of een ander adres verandert het gedrag of de PDF.
3. **Verwijderen kan vastlopen op andere modules.** `offerte_wissen` wist `offerte_versie`, `offerte_mail`, `offerte_inkoop` en `offerte`
   (`migraties/1013-termijnen-en-verwijderen.sql:49-54`), maar `offerte_web`, `offerte_link`, `offerte_web_upload` en `zending` verwijzen naar
   `offerte` zonder cascade (`migraties/1232-webofferte.sql:13`, `migraties/1320-offerte-link.sql:10`, `migraties/1253-webofferte-upload.sql:8`,
   `migraties/1189-klantportaal.sql:54`). De route controleert vooraf alleen akkoord, project en factuur (`sales.mjs:861-863`). Wat de
   gebruiker dan ziet is niet nagegaan `[onbekend]`.
4. **Dezelfde regel op meer plekken.** Totalen rekenen de server (`sales.mjs:78-82`), de kit (`offertekit/kit/build.py:267`) en het scherm
   (`sales/schermen.js:754-757`); de server vergelijkt de kit, het scherm niet. Een prijs ouder dan een jaar staat in `producten.mjs:147` en in
   `app.js:2630`. De Care-niveaus en reactietijden staan in de schermcode (`sales/schermen.js:59-82`) en in de review
   (`offerte-regels.mjs:70-78`), met een kennisbankartikel als bron. De projectsoorten staan in `offertestatus.js:19-25` en volgens het
   commentaar ook in `werk/kern.mjs`. Uurtarief en werkuren staan als vaste waarden in `offerte-regels.mjs:12` en `offerte-regels.mjs:30-32`,
   niet in de tabel `prijsregel`; de Care-tarieven in `rekenaar.js:24-44`.
5. **De interne kostprijs in een statisch script.** `rekenaar.js` bevat `interneKostprijs` (`rekenaar.js:33`) en wordt als statisch bestand
   geserveerd (`server.mjs:1187`); het scherm verbergt hem zonder `tarief.lezen` (`sales/schermen.js:713`). Wie `/rekenaar.js` kan ophalen op
   `app.` is niet nagegaan `[onbekend]`; op het portaal alleen de eigenaar (`server.mjs:280`).
6. **De verbodenlijst heeft een plafond.** Bij opstellen worden opgegeven termen, leveranciers en elk inkoopbedrag in vier schrijfwijzen samen
   afgekapt op vijftig (`sales.mjs:932-933`). Bij veel onderdelen of producten kan een inkoopbedrag buiten de controle vallen. Hoe vaak dat
   voorkomt `[onbekend]`.
7. **De import hangt aan de opmaak van de kit.** `offerte_lees.py` leest velden op de tekst van de labels in het Nederlands en Engels en op de
   breedte van de rail (`offerte_lees.py:20`, `offerte_lees.py:68-118`); een andere opmaak geeft lege velden. Het bestaat-al-controle rekent
   een sha256 over alle PDF's in de database per import (`sales.mjs:579-582`, met de opmerking dat het bij honderden offertes past).
8. **Harvest: alleen de eerste btw.** Een estimate met een tweede btw krijgt het juiste bedrag exclusief btw maar het percentage van de eerste
   (`sales.mjs:626-628`).
9. **Code zonder aanroep.** `producten-notion.mjs` heeft buiten de toets geen aanroep (`server.mjs:1946`), maar de toets draait in de keten
   (`toets-offerte-uit-mail.mjs:122-134`). `offerte_import_versies_wissen` wordt alleen in de toets aangeroepen
   (`toets-offerteimport.mjs:363`). `vlag` is geïmporteerd maar niet gebruikt (`sales.mjs:19`).
10. **Eén PDF tegelijk op één machine.** De kit draait Chrome headless en Python op de server, één bouw tegelijk, met een stop na 150 seconden
    (`sales.mjs:145-158`). Een volgende aanvraag wacht op de vorige. Het pad naar Python valt zonder `UREN_PYTHON` terug op een vast pad
    (`sales.mjs:35`).
11. **Akkoord leunt op het e-mailadres.** Of iemand akkoord mag zetten, beslist een vergelijking met een vast adres in `sales.mjs:57` en
    `sales.mjs:243`, los van de rechten; hetzelfde adres staat ook in `server.mjs:316` met de opmerking dat het niet geïmporteerd kan worden.
12. **Het keuzemenu in de lijst mist vervallen.** In de lijst zijn concept, verstuurd, akkoord en afgewezen te kiezen
    (`sales/schermen.js:258`); vervallen alleen in het detail (`sales/schermen.js:914`).
13. **De klantkeuze in de import is de eerste regel.** Zeker op naam rust op de eerste regel onder FACTUUR AAN met een sleutel zonder spaties
    (`sales.mjs:552-559`); twee klanten met dezelfde sleutel maken het twijfel, een klant met een iets andere schrijfwijze valt buiten de
    zekere weg.
14. **Akkoord en inkooptaken.** Een fout bij de inkooptaken wordt alleen gelogd en het akkoord gaat door (`sales.mjs:340-343`); het vangnet is
    volgens het commentaar een signaal in Orders (`sales.mjs:337-339`).
15. **De HTML van een import komt van de gebruiker.** Een meegestuurde HTML wordt bewaard en getoond in een kader zonder scripts en zonder
    netwerk (`sales.mjs:765`, `sales.mjs:1112-1113`, `sales/schermen.js:869`). Of de inhoud overeenkomt met de PDF wordt niet gecontroleerd
    `[onbekend]`.
16. **Het samenvoegscript werkt buiten de route en de rechten om.** `scripts/offerte-versie-samenvoegen.mjs` schrijft rechtstreeks in
    `offerte` en `offerte_versie` met de databaseverbinding van de app (`scripts/offerte-versie-samenvoegen.mjs:10`,
    `scripts/offerte-versie-samenvoegen.mjs:34-41`), niet via `statusWissel` of `POST /api/offerteimport`. Het herhaalt de stappen van de
    import met "nieuwe versie van" (`sales.mjs:281-284`, `sales.mjs:815-823`) in eigen SQL; de eisen staan op twee plekken
    (`scripts/offerte-versie-samenvoegen.mjs:24-29`, `sales.mjs:768-777`). Als actor in de audit staat de eerste actieve admin, niet wie het
    script draaide; is er geen actieve admin, dan stopt het script met een fout (`scripts/offerte-versie-samenvoegen.mjs:30`,
    `scripts/offerte-versie-samenvoegen.mjs:42`, `scripts/offerte-versie-samenvoegen.mjs:45`). Kolommen die niet in de lijst van
    `scripts/offerte-versie-samenvoegen.mjs:37-39` staan, houden de waarde van de oude offerte; of dat bij een import iets uitmaakt is
    `[onbekend]`. Of `<naar>` een project heeft, wordt niet gecontroleerd (`scripts/offerte-versie-samenvoegen.mjs:24-29`).
