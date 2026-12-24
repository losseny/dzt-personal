# Entiteiten: klanten

> **Status:** besloten als eerste versie (Losseny, 22 december 2026: *"oke akkoord"*); opgesteld door Claude. Wat onder "Nog te bepalen" staat is nog open.

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

In v1 heeft `klant` 22 kolommen: de klant zelf, de factuurgegevens, het profiel uit Notion en een instelling van het klantportaal.

| Entiteit | Wat erin staat | Verwijst naar | In v1 | Waarom apart |
|---|---|---|---|---|
| `Customer` | naam, taal, actief, via welke integrator, samengevoegd in welke klant | (`Customer`) | `klant` | |
| `CustomerBilling` | juridische naam, factuuradres, e-mail voor facturen, btw, KvK, valuta, betaaltermijn, betaalschema | `Customer` | kolommen op `klant` | regel 2: hoort bij elkaar en is alleen nodig voor facturen |
| `CustomerLocation` | naam en adres van een plek van de klant | `Customer` | geen; een project doet nu dienst als locatie | regel 4: een klant kan meer plekken hebben |
| `Contact` | een persoon bij de klant | `Customer`, (`CustomerLocation`) | `klant_contact` | regel 4 |
| `ServiceContract` | looptijd, bedrag per periode en inbegrepen minuten, voor een locatie van de klant | `Customer`, `CustomerLocation` | `care_contract` | regel 3; in v1 hangt het aan een project (voorstel Claude) |
| `CustomerSignal` | een mogelijke nieuwe klant en wat ermee is besloten | (`Customer`) | `klant_signaal` | regel 3 |

Documenten van een klant staan in `Document`, zie [oplevering.md](oplevering.md).

## Nog te bepalen

- **Locatie.** In v1 leest de klantkaart de projecten van een klant als zijn locaties. Een apparaat heeft zijn locatie als eigen kolom. Besloten: `CustomerLocation`, zodat je per locatie de projecten, tickets en apparaten ziet. Een klant kan meer locaties hebben. Besloten (Losseny, 22 december 2026: *"akkoord"*): een project heeft altijd één locatie. Voorstel: bij een ticket en een contactpersoon mag de locatie leeg zijn; een apparaat staat op één locatie.
- **Profiel.** `klant.profiel` en `klant_contact.props` zijn vrije velden in de vorm van Notion. Welke velden echte kolommen worden, moet per veld worden bekeken.
- **Klantportaal.** `portaal_alleen_offertes` hoort bij Mijn DZT en wordt daar uitgewerkt.
