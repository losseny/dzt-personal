# OFF-07 Een offerte opstellen uit onderdelen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een concept vullen uit onderdelen (hardware, licentie of dienst, met inkoop, verkoop, MSRP of producten uit de catalogus). De
  server rekent de verkoopprijzen, zet inkoop en leveranciers op de verbodenlijst, bewaart de calculatie intern en geeft netto, btw en
  totaal terug. Gebruikt door de wizard, de calculatie, het offerteconcept uit de mail, het Kantoor en de MCP-tools.
- **Stand in v1:** aan (`sales.mjs:883-958`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:884`); nieuwe producten of prijzen in de catalogus vragen `product.schrijven` (`sales.mjs:937`,
  `producten.mjs:195`); de calculatie komt alleen terug met `tarief.lezen` (`sales.mjs:957`).
- **Schermen:** geen eigen scherm; via OFF-06, OFF-09 en de teamkoppeling (`mcp.mjs`, `urenmcp/mcp.mjs`).
- **Routes, functie of taak:** `POST /api/offerteconcept` (`sales.mjs:883`).
- **Regels:**
  - soort kort, lang of care; 1 tot 6 onderdelen (`sales.mjs:886-887`);
  - een onderdeel heeft producten óf een bedrag (`sales.mjs:895`); met producten rekent `productRegels` (OFF-33) en volgt de soort het
    product (`sales.mjs:896-897`, `sales.mjs:900-906`);
  - een los onderdeel: een dienst vraagt `verkoop_cent`; hardware of licentie vraagt `inkoop_cent` en de server rekent de verkoop met de
    terugval-opslag uit de tabel `prijsregel` (`sales.mjs:919-925`, `producten.mjs:30-34`); `msrp_cent` alleen bij een licentie, nooit onder
    de inkoop; dan staat het in de waarschuwingen en bij Nog uitzoeken met wie het opgaf (`sales.mjs:910-918`);
  - bedragen zijn hele centen als tekst (`sales.mjs:888`);
  - titel (tot 300) en scope (tot 10.000) zijn nodig; andere tekstvelden hebben een maximum (`sales.mjs:934-936`);
  - de verbodenlijst krijgt de opgegeven termen, de leveranciers en elk inkoopbedrag in vier schrijfwijzen, samen hooguit vijftig
    (`sales.mjs:929-933`, `sales.mjs:71-75`);
  - hetzelfde product met twee prijzen in één offerte geeft 400 (`sales.mjs:938`);
  - welk concept: met `vervangt` het eigen concept (OFF-08), met `offerte_id` een leeg dossier van dezelfde klant (nooit een import,
    `sales.mjs:436-444`), anders een nieuw concept (OFF-05) (`sales.mjs:940-941`);
  - de regels in de offerte zijn alleen omschrijving en bedrag; de calculatie met inkoop en marge staat apart (`sales.mjs:943-948`);
  - `standaard_opmerkingen: false` laat de garantietekst weg (`sales.mjs:947`);
  - Nog uitzoeken (`open_punten`) krijgt de te lezen MSRP-regels, hooguit twintig (`sales.mjs:951`);
  - audit `offerte.opgesteld` met per onderdeel soort en marge (`sales.mjs:952-953`).
- **Gegevens:** schrijft `offerte` (titel, regels, opmerkingen, waarschuwingen, verboden, calculatie, soort, open_punten), via `vulAan`
  `product` en `product_prijs`; leest `prijsregel`, `product`, `product_prijs`, `product_rol`.
- **Toets:** `toets.mjs:1572` (Module 5B), `toets.mjs:1607` en `toets.mjs:1682` (productdatabase).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offerteconcept'` | `sales.mjs:883` |
| `bedragVormen`, `totalen` | `sales.mjs:72`, `sales.mjs:78` |
| `dossierVullen`, `eigenVervangen`, `nieuweOfferte` | `sales.mjs:436`, `sales.mjs:452`, `sales.mjs:415` |
| `productRegels`, `vulAan`, `standaardOpslag` | `producten.mjs:73`, `producten.mjs:193`, `producten.mjs:30` |
