# Entiteiten: sales

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

In v1 heeft `offerte` 55 kolommen (29 bij het maken en 26 later), met de regels en hoofdstukken als JSON. Een order bestaat niet als tabel: het overzicht rekent hem uit de offerte.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `WebsiteRequest` | een aanvraag via het formulier op de website | `Opportunity`? | `web_aanvraag` |
| `Prospect` | iemand die DZT zelf wil benaderen, met de reden en de stand | `Opportunity`? | `kantoor_lead`, `acquisitie_lead` |
| `Opportunity` | een kans: naam, fase, waarde, kans, verwachte datum | `Customer`?, `User` (eigenaar) | `deal` |
| `OpportunityAction` | een geplande vervolgactie, ook de eerdere | `Opportunity`, `User`? | `deal_actie` |
| `OpportunityActivity` | een contactmoment: mail, telefoon, bezoek | `Opportunity`, `User` | `deal_contact` |
| `OpportunityNote` | een notitie | `Opportunity`, `User` | `deal_notitie` |
| `OpportunityEvent` | wat er is gewijzigd | `Opportunity`, `User`? | `deal_historie`, `deal_opvolging` |
| `Quote` | nummer, titel, taal, soort, status | `Customer`, `Opportunity`? | `offerte` |
| `QuoteVersion` | een versie met bedragen, geldigheid en PDF; na uitgeven onveranderlijk | `Quote` | `offerte_versie` |
| `QuoteLine` | product, aantal, prijs, wel of geen optie | `QuoteVersion`, `Product`? | `offerte.regels` (JSON) |
| `QuoteSection` | een hoofdstuk met tekst | `QuoteVersion` | `offerte.hoofdstukken` (JSON) |
| `QuoteDelivery` | elke keer klaargezet of verstuurd | `QuoteVersion`, `User` | `offerte_mail` |
| `QuotePage` | de offerte als webpagina | `QuoteVersion` | `offerte_web` |
| `QuoteLink` | een persoonlijke link voor de klant | `Quote` | `offerte_link` |
| `QuoteComment` | een vraag of opmerking van de klant op de webpagina | `QuotePage`, `User`? | `offerte_web_opmerking` |
| `QuoteDecision` | akkoord of afgewezen: door wie, wanneer en met welke opties | `QuoteVersion` | `offerte_versie.besluit_*`, `offerte_web_besluit` |
| `Order` | wat de klant heeft besteld, met zijn eigen PO-nummer | `Customer`, `QuoteVersion`?, `Project`? | geen; `offerte.po_*`, `po_order` |
| `SalesFact` | een feit voor de acquisitie, met de bron | | `acquisitie_feit` |
| `CaseStudy` | een voorbeeldproject en of het gebruikt mag worden | `Customer`? | `acquisitie_bewijs` |

- Bij een akkoord ontstaat een `Order`. Facturen en inkoop verwijzen daarnaar in plaats van naar de offerte. De order verwijst zelf naar het project, zodat een project meer orders kan hebben, bijvoorbeeld bij meerwerk.
- Codes en toestellen bij een link (`offerte_link_code`, `offerte_link_toestel`) horen bij het inloggen van de klant.

## Nog te bepalen

- De calculatie (`calculatie`, `raming`) en de lessen voor AI (`offerte_les`) zijn niet uitgewerkt.
