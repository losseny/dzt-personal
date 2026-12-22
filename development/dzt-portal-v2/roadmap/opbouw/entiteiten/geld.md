# Entiteiten: geld

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `BankStatement` | een ingelezen afschrift met begin- en eindsaldo | | `bank_afschrift`, `bank_import` |
| `BankTransaction` | een bij- of afschrijving | `BankStatement`, `InvoicePayment`?, `SpendingCategory`? | `bank_transactie` |
| `CardStatement` | een periode van de AMEX-kaart en of die is vergoed | | `amex_import`, `amex_vergoeding`, `amex_fleur_mail` |
| `CardTransaction` | een afschrijving: zakelijk of privé, land, btw | `CardStatement`, `Project`?, `SpendingCategory`? | `amex_transactie` |
| `CardTransactionSuggestion` | een voorstel van AI hoe een AMEX-regel hoort, met ja of nee | `CardTransaction`, `Project`? | `amex_transactie.voorstel_*` |
| `SpendingCategory` | een soort uitgave | | `geld_categorie` |
| `CategoryRule` | welke tegenpartij vanzelf in welke categorie komt | `SpendingCategory` | `geld_regel` |
| `Budget` | een bedrag per maand en onderwerp | | `finance.begroting` |
| `RecurringCost` | een vaste last | | `finance.terugkerend` |
| `FinanceHistory` | oude boekingen, alleen lezen | | `finance.historie` |
| `CompanyFact` | een bedrijfsgegeven: registratie, contract of adviseur, met de bron | | `bedrijf_gegeven` |

- Een voorstel van AI voor een AMEX-regel staat in v1 in vier extra kolommen (`voorstel_*`). Dat wordt een eigen entiteit, zodat ook een Nee bewaard blijft.
- Een bon (`Expense`) en een AMEX-regel horen bij elkaar. De bon verwijst naar `CardTransaction`, zoals nu.
- Doelen en grenzen van het dashboard (`finance.instelling`, `finance.poort`) zijn niet uitgewerkt.
