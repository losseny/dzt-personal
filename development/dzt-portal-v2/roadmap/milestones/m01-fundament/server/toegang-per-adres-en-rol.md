# Feature: Toegang per adres en per rol

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [server](../../../../v1/modules/platform/server/server.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Bij elk verzoek bepaalt het portaal wie het is, welk adres het is en wat die persoon met zijn rol mag. Zonder aanmelding of zonder account volgt een duidelijk antwoord. De eigenaar heeft een tweede slot en een adres kan na te veel pogingen worden gepauzeerd.

## Vervangt uit v1

- SRV-07 - Hosts: welk adres welke paden doorlaat
- SRV-08 - De host van de team-MCP
- SRV-09 - De identiteit van een verzoek bepalen
- SRV-10 - De actieve gebruiker en zijn rechten
- SRV-11 - Antwoord zonder aanmelding of zonder account
- SRV-12 - Sloten per rol
- SRV-13 - Het portaal: wat alleen de eigenaar ziet en wat een rol mag lezen
- SRV-14 - Het tweede slot van de eigenaar aansluiten
- SRV-15 - Ingangen voor de identiteit
- SRV-16 - Limiet op pogingen per IP

## Stand in v1

Staat aan; de stand van het tweede slot van de eigenaar in productie is onbekend.

## Wat anders moet dan in v1

- Gaat mee, maar anders: in v2 doet het raamwerk de server, de router en het uitleveren van bestanden; wat blijft zijn de regels per adres en per rol (afbakening).
- knelpunt 3: De controle op de eigenaar komt uit een privémodule
- knelpunt 4: De eigenaar staat hard in de code
- knelpunt 13: Stand in het geheugen van één proces
- knelpunt 18: Lokaal is de eigenaar
- knelpunt 19: Geldrechten hangen aan één e-mailadres
- knelpunt 20: Twee keuringen voor een e-mailadres
- knelpunt 21: Oude adressen blijven open

## Hangt af van

Inloggen en uitloggen, rollen en rechten, sloten per adres en per rol en het tweede slot van de eigenaar (identiteit).

## Open vragen

Geen.
