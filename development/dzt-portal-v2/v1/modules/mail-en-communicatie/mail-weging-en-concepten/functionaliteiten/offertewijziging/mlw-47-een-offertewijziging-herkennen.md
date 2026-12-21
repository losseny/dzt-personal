# MLW-47 Een offertewijziging herkennen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Sinds het besluit van Losseny van 21 december 2026 hoort `mail/offertewijziging.mjs` bij deze module. Deze beschrijving vervangt [MLN-34](../../../mail-naar-werk/functionaliteiten/offertewijziging/mln-34-een-offertewijziging-herkennen.md).

- **Wat:** met vaste regels herkent het systeem dat een klant in een lopend salesgesprek vraagt de offerte aan te passen, of een technische vraag stelt over een typenummer. Dan plant de actieronde een mailactie `offertewijziging`. Twijfel is nee (`mail/offertewijziging.mjs:12`).
- **Stand in v1:** achter het beleid `offertewijziging`, beginwaarde `schaduw` (`migraties/606-offertewijziging.sql:11`). Alleen bij `schaduw` of `aan` komt er een actie; anders wordt de actie `geen` met reden `uit` (`mail/offertewijziging.mjs:60-62`). Echt uitgevoerd wordt hij alleen als het beleid `aan` staat (`mail/acties.mjs:310`). `[gecontroleerd]`
- **Wie:** geen gebruiker; de actieronde.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `herkenWijziging` (`mail/offertewijziging.mjs:40-51`) en `keurWijziging` (`mail/offertewijziging.mjs:57-63`), aangeroepen in `eenGesprek` van de actieronde (`mail/acties.mjs:303-305`; het bestand wordt geladen in `mail/acties.mjs:258`). De droogloop `scripts/droogloop-offertewijziging.mjs` (module mail-naar-werk) roept dezelfde functies aan (`scripts/droogloop-offertewijziging.mjs:5`).
- **Regels:**
  - Alleen in een salesgesprek; anders reden `geen-sales` (`mail/offertewijziging.mjs:41`). Een salesgesprek is in de actieronde: weging `sales`, een offerte met dit gesprek als aanvraag of een eerdere actie `sales`, `aanvraag` of `prijsaanvraag` (`mail/acties.mjs:243-245`). Alleen dan geeft de actieronde de berichten mee, elk hooguit 20000 tekens (`mail/acties.mjs:237-238`).
  - Alleen inkomende en uitgaande berichten tellen. Is het nieuwste niet inkomend, dan reden `beantwoord` (`mail/offertewijziging.mjs:42-44`).
  - Het domein van de klant is het domein van het eerste inkomende bericht dat niet van het eigen domein is. Komt het nieuwste bericht niet van dat domein, dan reden `andere-afzender` (`mail/offertewijziging.mjs:45-46`).
  - Geen leverancier: niet als het domein eerder een eigen mail met "prijsaanvraag" in het onderwerp kreeg (`mail/acties.mjs:228-230`) en niet als het domein in de vaste lijst `LEVERANCIERS` staat; anders reden `leverancier` (`mail/offertewijziging.mjs:47`, `mail/offertewijziging.mjs:22`).
  - Alleen het eigen deel van het nieuwste bericht telt (zonder citaat, `eigenDeel`, `mail/offertewijziging.mjs:48`). Het moet om aanpassing van een offerte vragen (een vast woordpatroon in het Nederlands en Engels, `AANPAS`) of een zin met een vraagteken en een typenummer bevatten (`TECHVRAAG`); anders reden `geen-wijziging` (`mail/offertewijziging.mjs:31-34`, `mail/offertewijziging.mjs:49`).
  - Een typenummer is een woord van hoofdletters en cijfers met minstens één streepje, minstens één cijfer en minstens één letter (`mail/offertewijziging.mjs:30-31`).
  - De actie heeft id `mailactie:offertewijziging:<bericht-id>`: één per binnenkomend klantbericht, niet per gesprek (`mail/offertewijziging.mjs:19-20`, `mail/offertewijziging.mjs:58`). Titel `Offertewijziging: ` met het onderwerp zonder `Re:`, `Fw:` en dergelijke, of `(geen onderwerp)`; hooguit 200 tekens (`mail/offertewijziging.mjs:58-59`).
  - Geen actie (`geen`) bij privé (ook als het onderwerp privé lijkt), reclame, een automaat, een onbekende afzender, iets dat ongedaan is gemaakt of beleid uit, in die volgorde (`mail/offertewijziging.mjs:60-62`).
  - De offertewijziging valt buiten het daglimiet van de mailacties; het eigen budget is het dagbudget van de concepten (`mail/acties.mjs:311-313`, zie MLW-49).
- **Gegevens:** geen tabel in deze functies; de actieronde schrijft `mail_actie` (MLW-09).
- **Toets:** `kantoor/toets-prijsaanvraag.mjs:91-110` (herkennen en de sleutel per bericht); tegen de database `kantoor/toets-prijsaanvraag.mjs:360-380` (beginstand schaduw, alleen vastgelegd met het bericht-id als sleutel). Deze toets staat in de keten (`package.json:18`) en los als `npm run toets:prijsaanvraag` (`package.json:115`).
- **Zekerheid:** `[gecontroleerd]`. De inhoud van `LEVERANCIERS` is niet gelezen (namen niet overgenomen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herkenWijziging`, `keurWijziging`, `TYPENR`, `AANPAS`, `TECHVRAAG` | `mail/offertewijziging.mjs:40`, `mail/offertewijziging.mjs:57`, `mail/offertewijziging.mjs:31`, `mail/offertewijziging.mjs:32`, `mail/offertewijziging.mjs:34` |
| De aanroep in de actieronde | `mail/acties.mjs:303-305` |
| Salesgesprek en leverancier in de query van de actieronde | `mail/acties.mjs:228-230`, `mail/acties.mjs:243-245` |
