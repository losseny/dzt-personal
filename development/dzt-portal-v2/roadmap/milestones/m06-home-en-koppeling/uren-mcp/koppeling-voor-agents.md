# Feature: De koppeling voor agents met rechten per rol

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een collega hangt zijn eigen agent aan het portaal, meldt zich aan met zijn eigen account en krijgt alleen de tools die bij zijn rechten passen. Elke schrijfactie heeft een plafond, kan veilig worden herhaald en krijgt een auditregel. Een beheerder leest en zet de limieten per persoon.

## Vervangt uit v1

- MCP-01 - Het adres en de aanmelding van de koppeling
- MCP-02 - Een MCP-verzoek afhandelen
- MCP-03 - De instructie die Claude van de server krijgt
- MCP-04 - Welke tools een gebruiker krijgt
- MCP-05 - Een schrijfactie van een groep: plafond, opdracht_id en audit
- MCP-06 - Antwoorden en foutmeldingen naar Claude
- MCP-07 - De limieten van een persoon lezen
- MCP-08 - De limieten van een persoon zetten

## Stand in v1

De koppeling, de aanmelding en de limieten staan aan; de tools zelf staan achter de hoofdschakelaar `uren.mcp` en de schakelaars per groep.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- knelpunt 3: Twee daglimieten die elkaar niet zien
- knelpunt 4: De naam uren dekt de lading niet meer
- knelpunt 5: Eén bestand voor tien domeinen
- knelpunt 6: De telling van verzoeken staat in het geheugen van één proces
- knelpunt 7: Per verzoek een nieuwe server met alle tools
- knelpunt 8: Herhaalbaarheid is optioneel en niet overal mogelijk
- knelpunt 12: Hosts, adressen en namen staan hard in het bestand
- knelpunt 13: De eigenaar wordt op twee plekken bepaald
- knelpunt 14: Vaste daggrenzen naast de tabel
- knelpunt 16: De instructie noemt tools die de gebruiker niet heeft
- knelpunt 18: Beschrijvingen zijn de enige plek voor sommige regels
- knelpunt 19: De uitleg voor het team loopt achter op de limieten
- knelpunt 20: Uren-tools staan altijd in de lijst

## Hangt af van

De rollen en rechten van het fundament (Milestone 1).

## Open vragen

Geen.
