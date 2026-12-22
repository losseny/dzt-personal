# Entiteiten: documenten en oplevering

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `Document` | titel, soort, status, waar het staat (Drive of portaal), zichtbaar voor de klant | `Customer`, `Project`?, `Ticket`? | `documenten`, `klant_document`, `stijl_document` |
| `DocumentVersion` | een versie met het bestand | `Document`, `User` | `documenten.versie`, `klant_document_versie` |
| `ScopeItem` | wat er in het project geleverd wordt: product, aantal, prijs | `Project`, `Product`? | `scope_product` |
| `ScopeChange` | meer- of minderwerk, met wie akkoord gaf | `Project`, `Product`? | `scope_wijziging` |
| `ProjectDelivery` | een oplevering: opmerking, datum, door wie | `Project`, `User` | `oplevering` |
| `DeliveryItem` | een punt op de lijst met de uitkomst | `ProjectDelivery` | `oplevering_punt` |
| `DeliveryInvitation` | een uitnodiging aan de klant om online akkoord te geven | `ProjectDelivery`, `Contact`? | `oplevering_uitnodiging` |
| `DeliveryApproval` | het akkoord: handtekening of online, naam en tijd, daarna onveranderlijk | `ProjectDelivery` | `oplevering.getekend_*`, `oplevering_akkoord` |
| `PackingSlip` | een pakbon met datum en adres | `Customer`, `Project`? | `pakbon` |
| `PackingSlipLine` | een regel op de pakbon | `PackingSlip` | `pakbon.regels` (JSON) |

- `Document` en `DocumentVersion` vervangen `CustomerDocument` en `CustomerDocumentVersion` uit [klanten.md](klanten.md).
- Pakketten die onderweg zijn (`ontvangst`, `zending`) en `scope_levering` horen bij Inkoop. Verslagen van meetings en opnames horen bij Notities.

## Nog te bepalen

- Voortgang (`voortgang_rij`) komt in v1 uit een Google Sheet of uit de plekken in de documentatie. Met een status op `MountingPoint` lijkt een aparte entiteit niet nodig, tenzij de sheets blijven.
