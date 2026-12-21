# KLA-31 Signalen Nieuwe klant? lezen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van mogelijke nieuwe klanten uit twee bronnen: mailgesprekken zonder klant waarin iemand van DZT de laatste 60 dagen schreef, met een extern domein of adres dat bij geen klant, contact of leverancier hoort; en open tickets zonder klant en project met werk erop. Met een voorstel voor de naam en een bestaande klant waarop het domein lijkt. Een regel, geen AI.
- **Stand in v1:** achter de flags `klant.signaal` (beginwaarde false) en `klant.signaal.schaduw` (beginwaarde true) (`migraties/1395-nieuwe-klant-signaal.sql:15-18`, `klanten/nieuw.mjs:20-21`). Uit: 404. Schaduw: alleen het aantal, geen signalen in beeld en een telling in het log (`klanten/nieuw.mjs:129-131`). Aan: de signalen. `[gecontroleerd]` voor de code; de stand in productie is `[onbekend]` (zie [open vragen](../../open-vragen.md)).
- **Wie:** alleen de eigenaar (`klanten/nieuw.mjs:123`, `isFitEigenaar` in `fit/routes.mjs:17`, doorgegeven in `server.mjs:933`); op het portaal staat de route in de lijst van de eigenaar (`server.mjs:307`).
- **Schermen:** portaal `/portaal#feedback`, blok Nieuwe klant? (`portaal/portaal.js:1582`, `portaal/portaal.js:1696-1737`); een teller op Home (`portaal/portaal.js:267`).
- **Routes, functie of taak:** `GET /api/nieuweklant` (`klanten/nieuw.mjs:127-135`), `signalen` (`klanten/nieuw.mjs:66-102`), `mailSignalen` (`klanten/nieuw.mjs:51-63`), `sleutelVan` (`klanten/nieuw.mjs:34-38`), `naamVoorstel` (`klanten/nieuw.mjs:41-45`), `lijktOp` (`klanten/nieuw.mjs:104-111`).
- **Regels:** tickets: soort `ticket`, zonder klant en project, niet klaar, geannuleerd of dubbel, met status bezig, review of wacht of met uren; hooguit 50 (`klanten/nieuw.mjs:70-74`). Mail alleen met `crm.postgres` aan (`klanten/nieuw.mjs:79-80`): gesprekken met koppelregel `geen_klant` zonder project, in een gewone mailbox, gewogen als niet privé, geen spam en geen factuur, met een bericht van het eigen domein in de laatste 60 dagen; hooguit 300; een onderwerp dat privé lijkt valt weg (`klanten/nieuw.mjs:81-93`). Geen sleutel voor het eigen domein, machine-adressen, leveranciers (de vaste lijst, afzenders van inkoopfacturen en de lijst `GEEN_KLANT` met subdomeinen), een bekend contact of een adres dat al bij een klant hoort (`klanten/nieuw.mjs:25-38`, `klanten/nieuw.mjs:95-96`); een algemene mailprovider telt per heel adres, anders per domein (`klanten/nieuw.mjs:37`); een sleutel die al gemaakt of nee kreeg, komt niet terug (`klanten/nieuw.mjs:55`, `klanten/nieuw.mjs:67`, `klanten/nieuw.mjs:77`). Nieuwste eerst, hooguit 12 in beeld (`klanten/nieuw.mjs:23`, `klanten/nieuw.mjs:101`, `klanten/nieuw.mjs:133`). Lijkt op: een domein van minstens 4 tekens dat in de naam van precies één actieve klant zit of andersom (`klanten/nieuw.mjs:104-111`). De keuzelijst voor de integrator bevat alleen klanten die zelf niet via een ander lopen (`klanten/nieuw.mjs:134`). In het log alleen tellingen (`klanten/nieuw.mjs:130`).
- **Gegevens:** leest `klant_signaal`, `werkitem`, `werk_uur`, `gebruiker`, `mail_koppelregel`, `mail_threads`, `mailboxes`, `mail_weging`, `mail_messages`, `mail_thread_projects`, `inkoopfactuur`, `klant`; de sleutels van `klantSleutels` (`mail/koppelregel.mjs:70`).
- **Toets:** `klanten/toets-nieuw.mjs:14` (de regels, puur), `klanten/toets-nieuw.mjs:58` (alleen de eigenaar, schaduw toont niets).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/nieuweklant'`, `signalen`, `sleutelVan`, `lijktOp` | `klanten/nieuw.mjs:127`, `klanten/nieuw.mjs:66`, `klanten/nieuw.mjs:34`, `klanten/nieuw.mjs:104` |
| `nkKaart` (scherm) | `portaal/portaal.js:1699` |
