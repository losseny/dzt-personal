# Entiteiten: inkoop

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `Supplier` | naam, website, klantnummer, merken | | `leverancier` |
| `SupplierContact` | een persoon bij de leverancier | `Supplier` | `leverancier_contact` |
| `SupplierBankAccount` | IBAN en tenaamstelling, door wie bevestigd | `Supplier`, `User`? | `inkoop_leverancier` |
| `PriceRequest` | een prijsaanvraag en wanneer op te volgen | `Supplier`, `Quote`? | `offerte_inkoop` |
| `PurchaseOrder` | wat DZT bestelt: nummer, leverdatum, adres, status | `Supplier`, `Order`?, `Project`?, `ProjectTask`? | `inkooporder` |
| `PurchaseOrderLine` | product, aantal, prijs | `PurchaseOrder`, `Product`? | `inkooporder.regels` (JSON) |
| `Shipment` | een pakket: vervoerder, volgnummer, verwacht, binnen op, door wie | `PurchaseOrder`?, `Project`?, `User`? | `ontvangst`, `zending`, `scope_levering` |
| `PurchaseInvoice` | een factuur van een leverancier: nummer, bedrag, datum, status | `Supplier`?, `PurchaseOrder`?, `Project`? | `inkoopfactuur` |

- De status van de inkoop (`orderstatus` 1 tot en met 5) staat in v1 op zowel ticket als projecttaak. Die staat straks alleen op `PurchaseOrder`.
- Een IBAN staat apart, omdat een gewijzigd rekeningnummer eerst bevestigd moet worden voordat er betaald wordt.
- Het lezen van facturen uit de mail zit in `infrastructure`. De overdracht naar Exact is `AccountingExport`, zie [facturen.md](facturen.md).
