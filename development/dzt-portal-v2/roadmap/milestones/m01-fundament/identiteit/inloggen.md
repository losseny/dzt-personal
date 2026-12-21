# Feature: Inloggen en uitloggen

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [identiteit](../../../../v1/modules/platform/identiteit/identiteit.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [inloggen](../../../inloggen.md), [eisen](../../../eisen.md), [drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een teamlid logt in en uit op het portaal. Een agent heeft een eigen account. Na te veel pogingen vanaf een adres volgt een pauze en verlopen sessies worden opgeruimd. Voor gevoelige onderdelen is een extra bevestiging nodig.

## Vervangt uit v1

- IDT-01 - Een Access-JWT keuren
- IDT-02 - Per adres een eigen Access-app
- IDT-03 - Lokaal is de eigenaar
- IDT-04 - Het agent-account
- IDT-05 - Inloggen met Google
- IDT-06 - De eigen sessie
- IDT-07 - Uitloggen op dit toestel
- IDT-08 - De inlogpagina
- IDT-09 - Limiet op pogingen per IP
- IDT-13 - Verlopen sessies opruimen
- IDT-14 - Access-bevestiging naast de sessie voor gevoelige routes

## Stand in v1

Staat aan. Inloggen gaat via Cloudflare Access per adres en met Google op app. en uren.; lokaal geldt als de eigenaar. Het agent-account begint inactief.

## Wat anders moet dan in v1

- Gaat mee, maar anders: inloggen en rechten gelden voor alle drie de portalen, Neryx en de agents (afbakening).
- De keuze van de inlogdienst is uitgesteld (inloggen.md).
- Eisen 6 en 7: Neryx krijgt toegang met een sleutel per box en agents krijgen rechten per rol (eisen.md).
- knelpunt 2: Vier wegen naar een identiteit, per adres verschillend
- knelpunt 14: Staat in het geheugen van het proces
- knelpunt 15: De tabel `sessie` wordt gedeeld
- knelpunt 16: Geen audit bij uitloggen en bij een geweigerde login
- knelpunt 21: Twee documenten beschrijven de login verschillend van de code

## Hangt af van

De server (toegang per adres en per rol); de gegevens van het platform (identiteit en rechten).

## Open vragen

Welke inlogdienst v2 gebruikt (inloggen.md).
