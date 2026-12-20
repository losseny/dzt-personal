# ACH-22 Namen en patronen in een tekst vervangen door codes

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het filter vervangt in een tekst de namen van klanten, contactpersonen en afzenders en vaste patronen (e-mailadres, IBAN, IP-adres, telefoonnummer) door codes zoals `[KLANT_1]` of `[EMAIL_2]`. Het geeft de nieuwe tekst terug met een sleutel om de codes later terug te zetten.
- **Stand in v1:** de functie is aan; of een tekst naar het model ook echt gemaskeerd wordt, hangt af van de stand van ACH-25. Twee plekken in andere modules gebruiken deze functie rechtstreeks (zie [koppelingen](../../koppelingen/andere-modules.md)).
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `maakFilter(namen, { eigenDomeinen, nooit })` (`privacyfilter.mjs:118-169`) met daarin `maskeer(invoer)` (`privacyfilter.mjs:134-167`).
- **Regels:**
  - De soorten codes zijn `KLANT`, `PERSOON`, `BEDRIJF`, `EMAIL`, `IBAN`, `IP` en `TEL` (`privacyfilter.mjs:51`).
  - Staat er in de tekst al iets in de vorm van een code van een bekende soort, dan blijft dat staan en beginnen de nieuwe nummers erboven (`privacyfilter.mjs:137-141`).
  - Dezelfde waarde krijgt binnen één tekst dezelfde code; witruimte in een waarde wordt één spatie (`privacyfilter.mjs:142-146`).
  - Eerst de vaste patronen, daarna de namen (`privacyfilter.mjs:160-165`). Een e-mailadres van een eigen domein blijft staan (`privacyfilter.mjs:57`, `privacyfilter.mjs:132`). Een IP-adres telt alleen als elk deel hooguit 255 is (`privacyfilter.mjs:59`). Een telefoonnummer is internationaal met `+` of `00`, of Nederlands met een 0 en negen cijfers; een datum met jaartal telt niet (`privacyfilter.mjs:60-61`).
  - Namen uit de lijst tellen als hun platte vorm in de platte tekst staat; een afgeleide alleen onder de voorwaarde van ACH-23 (`privacyfilter.mjs:147-149`).
  - Namen uit mailkoppen in de tekst zelf tellen ook: "Naam <adres>", de vorm met de achternaam voorop en de vorm met een streep en een bedrijf. De naam wordt een `PERSOON`; elk deel van het domein van vier tekens of meer dat geen gratis maildienst is wordt een `BEDRIJF`. Een kop van een eigen domein telt niet (`privacyfilter.mjs:65-69`, `privacyfilter.mjs:153-159`, `privacyfilter.mjs:45`).
  - Bij het vervangen gaat de langste naam eerst. Een afgeleide wordt alleen vervangen als het laatste woord in de tekst met een hoofdletter begint (`privacyfilter.mjs:161-165`, `privacyfilter.mjs:71`).
  - `mis` telt de treffers van het patroon waarvoor geen schrijfwijze in de lijst werd gevonden; die tekst blijft staan (`privacyfilter.mjs:148`, `privacyfilter.mjs:164`).
  - Het antwoord is `{ tekst, sleutel, aantal, mis }`; `aantal` is het aantal nieuwe codes per soort (`privacyfilter.mjs:144`, `privacyfilter.mjs:166`).
  - De sleutel wordt nergens bewaard: hij bestaat alleen in het antwoord van deze functie (`privacyfilter.mjs:136`, `privacyfilter.mjs:166`).
- **Gegevens:** geen tabel in deze functie; de namen komen uit ACH-26.
- **Toets:** `privacyfilter.mjs:276-335`, `privacyfilter.mjs:404-417` (snelheid en lange rijen tekens).
- **Zekerheid:** `[gecontroleerd]`. De reguliere uitdrukkingen zijn gelezen, niet met eigen invoer uitgeprobeerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakFilter`, `maskeer` | `privacyfilter.mjs:118`, `privacyfilter.mjs:134` |
| `VAST` (de vaste patronen) | `privacyfilter.mjs:56` |
| `KOP`, `KOP_OM`, `KOP_STREEP` | `privacyfilter.mjs:66`, `privacyfilter.mjs:67`, `privacyfilter.mjs:69` |
| `CODE`, `SOORTEN` | `privacyfilter.mjs:52`, `privacyfilter.mjs:51` |
