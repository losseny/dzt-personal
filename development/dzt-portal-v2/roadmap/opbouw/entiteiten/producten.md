# Entiteiten: producten

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md). Een eigen groep, omdat offertes, projecten en inkoop alle drie producten gebruiken.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `Product` | code, naam, fabrikant, eenheid, kenmerken, actief | `ProductCategory` | `product` |
| `ProductCategory` | een groep producten, zoals camera of licentie, met de standaard prijsregel | `PriceRule`? | `product_rol`, `product.soort` |
| `ProductPrice` | inkoopprijs en verkoopprijs vanaf een datum | `Product`, `Supplier`? | `product_prijs` |
| `PriceRule` | hoe een verkoopprijs wordt berekend: opslag, korting of vast | | `prijsregel` |
| `PriceRuleChange` | de eerdere waarden van een prijsregel | `PriceRule`, `User` | `prijsregel_historie` |

De foto en het gegevensblad van een product zijn een `RemoteDocument`.
