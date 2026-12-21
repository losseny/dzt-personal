# OFF-33 De verkoopprijs per product berekenen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een onderdeel met producten en aantallen rekent de server de verkoopprijs, de inkoop, de leveranciers en de herkomst per
  regel, met waarschuwingen. Het onderdeel heeft producten van één soort. Gebruikt door OFF-06, OFF-07 en OFF-10.
- **Stand in v1:** aan; geen route, alleen de functie `productRegels` (`producten.mjs:73-190`). `[gecontroleerd]`.
- **Wie:** wie een offerte opstelt (`offerte.schrijven`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `productRegels` (`producten.mjs:73`), aangeroepen vanuit `POST /api/offerteconcept` (`sales.mjs:896`).
- **Regels:**
  - 1 tot 20 producten, aantal 1 tot 100.000, code of naam, `inkoop_cent` of `verkoop_cent` maar niet allebei, `msrp_cent` niet samen met
    `verkoop_cent` (`producten.mjs:74-81`);
  - de prijs voor het aantal: de grootste staffel tot en met het aantal, niet ouder dan de gewone prijs (`producten.mjs:87-89`);
  - de geldende prijsregel: een eigen opslag op het product, anders de eigen prijsregel, anders die van de rol, anders `standaard`
    (`producten.mjs:25-28`);
  - vaste prijs zonder opslag bij regel `vast` (de verkoopprijs), bij regel `msrp` (MSRP min de korting) of als er alleen een verkoopprijs is
    (`producten.mjs:129-140`);
  - anders de inkoop maal de opslag, half naar boven afgerond op het totaal van het onderdeel (`producten.mjs:150-153`,
    `producten.mjs:177-187`); zonder bruikbare regel de terugval uit `prijsregel` 'standaard' met een waarschuwing
    (`producten.mjs:90`, `producten.mjs:178-179`);
  - een eigen MSRP mag alleen bij een licentie en niet onder de inkoop; het wordt een vaste prijs, de catalogus blijft gelijk en een
    afwijking van de catalogus-MSRP komt bij wat de eigenaar naleest (`producten.mjs:102-120`);
  - een prijs in een andere valuta dan EUR geeft 400 zonder omrekening (`producten.mjs:126`);
  - waarschuwingen bij een verlopen prijs, een prijs ouder dan een jaar, een nieuwe prijs of een nieuw product (`producten.mjs:127`,
    `producten.mjs:144-147`, `producten.mjs:171`); ze noemen geen inkoopbedrag of leverancier (`producten.mjs:71`);
  - een onbekend product met naam, soort en prijs wordt een aanvulling; zonder code maakt de server er een uit de naam, uniek gemaakt
    met een volgnummer (`producten.mjs:154-174`);
  - een inactief product geeft 400 (`producten.mjs:103`, `producten.mjs:122`).
- **Gegevens:** leest `product`, `product_prijs`, `product_rol`, `prijsregel`.
- **Toets:** `toets.mjs:1607`, `toets.mjs:1682`, `toets-offerte-uit-mail.mjs:145-154`.
- **Zekerheid:** `[gecontroleerd]`. De opslagfactoren zelf staan in de migratie (`migraties/1586-productdatabase.sql:55-65`) en komen uit
  Strategie (B.9); niet overgenomen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `productRegels`, `prijsVoor`, `regelVan` | `producten.mjs:73`, `producten.mjs:89`, `producten.mjs:27` |
| `HUIDIG`, `STAFFEL`, `standaardOpslag` | `producten.mjs:19`, `producten.mjs:22`, `producten.mjs:30` |
