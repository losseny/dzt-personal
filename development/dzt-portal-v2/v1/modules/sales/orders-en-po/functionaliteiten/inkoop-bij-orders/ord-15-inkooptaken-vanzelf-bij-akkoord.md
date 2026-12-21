# ORD-15 Inkooptaken vanzelf bij akkoord

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zodra een offerte op akkoord gaat en er een project is, maakt het systeem per leverancier één inkoopregel in dat project: een projecttaak "Inkoop: <leverancier> (<offertenummer>)" met orderstatus en een lijst van artikelen en aantallen. Een regel, geen AI.
- **Stand in v1:** aan; geen flag (`sales.mjs:340-343`, `orders/inkooptaken.mjs:71-113`). `[gecontroleerd]`.
- **Wie:** wie de offerte op akkoord zet (de knop in Sales of de lokale MCP-tool `offerte_akkoord`); de functie keurt zelf geen recht (`orders/inkooptaken.mjs:4`, `orders/inkooptaken.mjs:71`).
- **Schermen:** geen eigen scherm; de taken staan in het project (Werk) en tellen in Orders.
- **Routes, functie of taak:** `maakInkooptaken` (`orders/inkooptaken.mjs:71-113`), aangeroepen in de statuswissel naar akkoord van `sales.mjs` achter een savepoint (`sales.mjs:340-343`). Hulpfuncties `inkoopArtikelen`, `leverancierVan`, `taakTekst` (`orders/inkooptaken.mjs:36-65`).
- **Regels:**
  - Niets als de offerte niet op akkoord staat, geen project heeft, het project is afgerond, er een externe partner aan het project hangt, de taken voor deze offerte al eens gemaakt zijn (audit `order.inkooptaken`) of het project al inkoopregels heeft die niet van deze regel komen (ook tickets met orderstatus) (`orders/inkooptaken.mjs:73-85`).
  - Wat inkoop is: met calculatie de producten per onderdeel dat geen dienst is, of het onderdeel zelf als het geen product heeft; zonder calculatie de offerteregels met een artikelcode vooraan (`inkoopRegels` van `po/po.mjs`) (`orders/inkooptaken.mjs:36-45`).
  - Een catalogusproduct van soort dienst telt niet; zonder calculatie telt een code buiten de catalogus alleen met letters en cijfers (`orders/inkooptaken.mjs:93-97`).
  - Leverancier: de leverancier van de nieuwste prijsrij als die op precies één bekende leverancier past; anders het merk dat bij precies één leverancier staat; anders de leverancier uit de catalogus zoals hij er staat; anders "leverancier kiezen" (`orders/inkooptaken.mjs:54-59`, `orders/inkooptaken.mjs:87-89`, `orders/inkooptaken.mjs:98`).
  - Orderstatus 2 (te bestellen) met een leverancier, 1 zolang de leverancier gekozen moet worden (`orders/inkooptaken.mjs:26-27`, `orders/inkooptaken.mjs:108`).
  - In de taak een tabel `| Veld | Waarde |` met Leverancier en de artikelen; bedragen worden uit namen gehaald; nooit bedragen of marges (`orders/inkooptaken.mjs:28-30`, `orders/inkooptaken.mjs:61-65`).
  - In de fase waarvan de naam met "Inkoop" begint, anders zonder fase; nummer na het hoogste in die fase; `bron` `hand` (`orders/inkooptaken.mjs:102-108`).
  - Project en offerte vergrendeld; `project.row_version` omhoog; audit `order.inkooptaken` met project-id en stap-ids (`orders/inkooptaken.mjs:72`, `orders/inkooptaken.mjs:76`, `orders/inkooptaken.mjs:110-111`).
  - Een fout draait alleen de taken terug; het akkoord gaat door (`sales.mjs:337-343`).
- **Gegevens:** leest `offerte`, `project`, `project_partner`, `audit_event`, `projectstap`, `werkitem`, `product`, `product_prijs`, `projectfase`; schrijft `projectstap`, `project`, `audit_event`.
- **Toets:** `orders/toets.mjs:918-1082`.
- **Zekerheid:** `[gecontroleerd]`; de lijst `LEVERANCIERS` (`kantoor/leveranciers.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakInkooptaken`, `inkoopArtikelen`, `leverancierVan`, `taakTekst`, `zonderBedrag` | `orders/inkooptaken.mjs:71`, `orders/inkooptaken.mjs:36`, `orders/inkooptaken.mjs:54`, `orders/inkooptaken.mjs:62`, `orders/inkooptaken.mjs:30` |
| De aanroep bij akkoord | `sales.mjs:340` |
