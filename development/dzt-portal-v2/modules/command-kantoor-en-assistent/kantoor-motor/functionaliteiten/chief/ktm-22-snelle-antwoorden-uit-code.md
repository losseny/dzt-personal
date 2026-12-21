# KTM-22 Snelle antwoorden uit code

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een korte vraag aan Chief over de agenda van vandaag of morgen, de uren van deze week, de open todo's of "mijn dag" krijgt meteen antwoord van de server, zonder model en zonder daglimiet.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** de eigenaar, alleen in het gesprek met Chief.
- **Schermen:** het gesprek met Chief (Kantoor en Vandaag).
- **Routes, functie of taak:** `POST /api/kantoor {medewerker: 'chef', tekst}` (`kantoor/routes.mjs:642-656`); `snelAntwoord` (`kantoor/kern.mjs:95-115`).
- **Regels:** alleen bij een tekst van hooguit 80 tekens (`kantoor/kern.mjs:97`). "Mijn dag" en verwante zinnen alleen als het hele bericht zo'n vraag is (`DAGVRAAG`, `kantoor/kern.mjs:119-120`). Niet bij een zaak, Zoek uit, Aanpassen of een vraag vanuit Je dag (`kantoor/routes.mjs:644-648`). Is de bron niet gelezen, dan het model (`kantoor/kern.mjs:92-93`). Het antwoord op "mijn dag" is privé: het staat in het gesprek maar gaat nooit als geschiedenis naar het model (`kantoor/routes.mjs:653-654`). Een dagvraag vraagt bij de volgende ronde een nieuwe dagzin (`kantoor/routes.mjs:650`; die staat uit, KTM-24).
- **Gegevens:** schrijft `kantoor_bericht`; leest `uur`, `gebruiker` en de agenda en todo's via de lezers (KTM-23).
- **Toets:** `kantoor/toets.mjs:455`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `snelAntwoord`, `isDagVraag`, tak `snel` in de POST | `kantoor/kern.mjs:95`, `kantoor/kern.mjs:120`, `kantoor/routes.mjs:648` |
