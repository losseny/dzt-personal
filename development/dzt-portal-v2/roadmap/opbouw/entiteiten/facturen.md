# Entiteiten: facturen

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

In v1 heeft `factuur` 34 kolommen: de factuur zelf, de PDF, de betaling en de overdracht naar Exact.

| Entiteit | Wat erin staat | Verwijst naar | In v1 | Waarom apart |
|---|---|---|---|---|
| `Invoice` | klant, project, nummer, datum, vervaldatum, btw, status, bij een creditnota de factuur die hij crediteert | `Customer`, (`Project`), (`Order`), (`Invoice`) | `factuur` | |
| `InvoiceLine` | omschrijving, aantal, prijs, bedrag en waar de regel vandaan komt: een uur, rit, bon of contract | `Invoice`, (`TimeEntry`), (`Ride`), (`Expense`), (`ServiceContract`) | `factuur_regel` | regel 4 |
| `InvoiceDocument` | de PDF zoals hij is uitgegeven, met de gegevens van dat moment | `Invoice` | `pdf`, `pdf_sha256`, `snapshot` | regel 2: leeg zolang het een concept is en daarna onveranderlijk |
| `InvoicePayment` | bedrag, datum en wie het heeft gezet | `Invoice`, (`User`) | `betaald_*` | regel 4: zo kan een klant ook in delen betalen |
| `InvoiceDelivery` | elke keer dat de factuur per mail is klaargezet of verstuurd | `Invoice`, (`User`) | `factuur_mail` | regel 3 en 4 |
| `AccountingExport` | wat wanneer naar Exact is gegaan en met welke uitkomst | (`Invoice`), (`PurchaseInvoice`) | `factuur_exact`, `overdracht_*`, `exact_verzending` | regel 3; ook inkoopfacturen gaan naar Exact |
| `PaymentTerm` | een termijn: percentage en omschrijving, bij een klant of offerte | (`Customer`), (`Quote`) | `betaalschema` (JSON) | regel 4 |
| `HarvestInvoice` | de oude facturen uit Harvest, alleen lezen | (`Customer`) | `harvest_factuur` | regel 1: andere bron, niet te wijzigen |

De teller voor de nummers is een kleine tabel zonder eigen module.

## Waarom een creditnota geen eigen entiteit is

V1 heeft een kolom `soort` met `factuur` en `credit`. Volgens regel 1 zou dat splitsen betekenen. Toch niet: een creditnota heeft dezelfde regels, nummering, btw, PDF en verzending. Een eigen entiteit zou dat allemaal verdubbelen.

## Regels die blijven

- Een nummer wordt pas gegeven bij het uitgeven, zodat er geen gaten ontstaan.
- Een uitgegeven factuur verandert niet meer.
- Een uur, rit of bon staat op hooguit een geldige factuur.
