# ACH-26 De namenlijst laden en verversen

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server leest de stand van het filter en bouwt de lijst van namen uit de database: klanten, contactpersonen en wat nooit een code mag worden (het eigen team en de merken uit de productcatalogus).
- **Stand in v1:** aan; in de stand `uit` worden de namen niet gelezen.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; de taak `privacyfilter` staat in ACH-13.
- **Routes, functie of taak:** geen route; de taak `privacyfilter` met interval `10 * 60e3` en één ronde bij de start (`server.mjs:1746-1747`); `laadFilter(db)` (`privacyfilter.mjs:237-247`), `bouwFilter(db)` (`privacyfilter.mjs:222-230`).
- **Regels:**
  - Is de stand in de instelling niet `schaduw` of `aan`, dan wordt het filter uitgezet en geeft de ronde `uit` (`privacyfilter.mjs:238-239`).
  - Klanten: `naam` en `juridische_naam` van elke klant die geen demo is, als soort `KLANT` (`privacyfilter.mjs:223`, `privacyfilter.mjs:227`).
  - Contactpersonen: de titel uit `props` van `klant_contact` voor rijen die niet weg zijn, als soort `PERSOON` met de naam van hun klant als `bij` (`privacyfilter.mjs:220`, `privacyfilter.mjs:224`, `privacyfilter.mjs:228`).
  - Nooit een code: de namen van gebruikers met een e-mailadres op het eigen domein, de fabrikanten uit `product` en de vaste eigen namen (`privacyfilter.mjs:225`, `privacyfilter.mjs:229`, `privacyfilter.mjs:27-28`).
  - Lukt het bouwen niet in de stand `aan`, dan blijft het vorige filter staan of, zonder vorig filter, een filter dat altijd faalt; de fout gaat door naar het register. In de schaduw blijft bij een fout het vorige filter met de vorige stand staan (`privacyfilter.mjs:233`, `privacyfilter.mjs:240-244`).
  - Lukt het lezen van de instelling zelf niet, dan verandert er niets (`privacyfilter.mjs:238`).
  - Bij succes geeft de ronde `ok` (`privacyfilter.mjs:245-246`).
  - Alleen het proces dat deze ronde draait heeft een geladen filter (commentaar `privacyfilter.mjs:16-17`).
- **Gegevens:** leest `instelling` (sleutel `privacyfilter`), `klant`, `klant_contact`, `gebruiker`, `product`.
- **Toets:** `privacyfilter.mjs:378-402`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laadFilter`, `bouwFilter`, `DICHT` | `privacyfilter.mjs:237`, `privacyfilter.mjs:222`, `privacyfilter.mjs:233` |
| De taak `privacyfilter` | `server.mjs:1746` |
