# ORD-29 Een inkooporder maken

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het team maakt op een inkooptaak een PO aan de leverancier. De PO krijgt een nummer `PO-<jaar>-<NNN>`, een PDF zonder bedragen en zonder klantnaam, de PDF gaat in Drive en de inkoopregel gaat op besteld. Het systeem verstuurt niets: de collega mailt de PDF zelf.
- **Stand in v1:** achter de flag `werk`, beginwaarde false (`inkooporder/inkooporder.mjs:119`, `migraties/1020-werk.sql:135`). `[gecontroleerd]`.
- **Wie:** het team, zoals ORD-27.
- **Schermen:** de knop Maak PO in `/inkooporder#stap/<id>`, met een bevestiging; daarna opent de PDF of een melding met Open pdf (`inkooporder/scherm.js:47-62`).
- **Routes, functie of taak:** `POST /api/inkoopordertaak/:id` (`inkooporder/inkooporder.mjs:147-200`); `regelsUit`, `heeftBedrag`, `noemtKlant`, `projectCode`, `poHtml`, `internMap`, `uploadPdf` (`inkooporder/inkooporder.mjs:49-116`). Ook de teamkoppeling (ORD-32).
- **Regels:**
  - De taak vergrendeld; niet in een afgerond project; niet op een taak die klaar is (`inkooporder/inkooporder.mjs:149-152`).
  - Leverancier 1 tot 200 tekens; offertenummer van de leverancier verplicht, 1 tot 100; opmerking hooguit 2000; leverdatum leeg of vandaag of later; taal `nl` of `en` (`inkooporder/inkooporder.mjs:153-158`).
  - Regels: 1 tot 200, omschrijving 1 tot 300 tekens, code hooguit 60, aantal een heel getal van 1 tot 100000 (`inkooporder/inkooporder.mjs:61-71`).
  - Geen bedragen: een euroteken, `EUR`, `USD`, `$` of `£` met een getal in een regel, het offertenummer, de opmerking of de leverancier geeft 400 (`inkooporder/inkooporder.mjs:68`, `inkooporder/inkooporder.mjs:72`, `inkooporder/inkooporder.mjs:160`).
  - Afleveradres: leeg betekent het kantooradres uit `bedrijf`; zonder kantooradres 400 (`inkooporder/inkooporder.mjs:162-164`).
  - De klantnaam (hele naam of een woord van minstens 4 letters dat geen algemeen woord uit een vaste lijst is) mag niet in leverancier, offertenummer, opmerking of regels staan; het afleveradres wordt niet gekeurd (`inkooporder/inkooporder.mjs:51-58`, `inkooporder/inkooporder.mjs:165-166`).
  - Zonder toestemming voor Drive 409 en geen PO (`inkooporder/inkooporder.mjs:167-168`).
  - Nummer: per jaar het hoogste plus één, onder een advisory lock voor de duur van de transactie; nooit hergebruikt (`inkooporder/inkooporder.mjs:169-173`, `migraties/1410-inkooporder.sql:7`).
  - De referentie op de PDF is PO-nummer plus projectcode: `project.code` als die kort en zonder spaties is, anders `P-<id>` (`inkooporder/inkooporder.mjs:48-49`, `inkooporder/inkooporder.mjs:85`).
  - De PDF: HTML in de stijl van DZT met leverancier, offerte van de leverancier, referentie, afleveradres, leverdatum (of "in overleg"), de regels, de zin "Prijzen en voorwaarden volgens uw offerte nr. …", de opmerking en de bedrijfsgegevens; omgezet met `maakPdf` van `factuur_pdf.mjs` (`inkooporder/inkooporder.mjs:74-97`, `inkooporder/inkooporder.mjs:178`).
  - `orderstatus_voor`: de stand van de taak voor de eerste geldige PO (`inkooporder/inkooporder.mjs:174-176`).
  - Staat de taak lager dan 3, dan op 3 (besteld), met `nog_naar_notion` en `row_version`; `project.row_version` omhoog (`inkooporder/inkooporder.mjs:182-186`).
  - Drive als laatste: de projectmap, of eerst een nieuwe documentatiemap via `maakDocmap`; daarin de submap die eindigt op "Intern DZT (nooit delen)", of een nieuwe; mislukt Drive, dan 502 en gaat alles terug (`inkooporder/inkooporder.mjs:187-196`, `inkooporder/inkooporder.mjs:100-107`).
  - De PDF staat ook in de tabel (`inkooporder/inkooporder.mjs:179-181`).
  - Audit `inkooporder.gemaakt` met project-id, stap-id, de orderstatus van en naar en het aantal regels (`inkooporder/inkooporder.mjs:198`).
  - Het scherm keurt vooraf regels, leverancier, offertenummer en afleveradres en zet de knop uit tijdens het versturen; het stuurt geen Idempotency-Key (`inkooporder/scherm.js:48-57`).
- **Gegevens:** leest `projectstap`, `project`, `klant`, `instelling`, `inkooporder`; schrijft `inkooporder`, `projectstap`, `project`, `audit_event`; extern Google Drive.
- **Toets:** `inkooporder/toets.mjs:87-121`, `inkooporder/toets.mjs:139-153`.
- **Zekerheid:** `[gecontroleerd]`; `maakDocmap`, `vervang`, `documentHtml` en `maakPdf` zijn niet gelezen (andere modules).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoopordertaak/:id'`, `regelsUit`, `noemtKlant`, `poHtml`, `internMap`, `uploadPdf` | `inkooporder/inkooporder.mjs:147`, `inkooporder/inkooporder.mjs:61`, `inkooporder/inkooporder.mjs:52`, `inkooporder/inkooporder.mjs:84`, `inkooporder/inkooporder.mjs:100`, `inkooporder/inkooporder.mjs:110` |
| De knop Maak PO | `inkooporder/scherm.js:47` |
