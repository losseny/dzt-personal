# Feature: Documenten en mails in huisstijl

> **Status:** gepland
> **Milestone:** [Milestone 1: Het fundament](../m01-fundament.md)
> **Module in v1:** [Schil](../../../../v1/modules/schil-en-home/schil/schil.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md), [de assistent](../../../assistent.md)

## Wat de gebruiker kan

Een medewerker of zijn agent leest de huisstijl, maakt een document in huisstijl als PDF met een vaste opmaak en maakt een nieuwe versie. Een keuring controleert vorm en inhoud van een document of mail en de gemaakte PDF. Hij ziet de lijst van eigen documenten, opent de PDF en maakt een mail op in huisstijl. De beheerder werkt de vaste kopieën van `dzt-style` bij en zet de schakelaar `mcp.stijl`.

## Vervangt uit v1

- SCH-42 - De huisstijl lezen
- SCH-43 - Een document in huisstijl maken als PDF
- SCH-44 - De keuring van vorm en inhoud van een document of mail
- SCH-45 - De vaste opmaak van het document
- SCH-46 - De controle van de gemaakte PDF
- SCH-47 - Een nieuwe versie van een eigen document
- SCH-48 - De lijst van eigen documenten en de PDF openen
- SCH-49 - Een mail opmaken in huisstijl
- SCH-50 - De vaste kopieën van `dzt-style` bijwerken en controleren
- SCH-51 - De schakelaar `mcp.stijl` zetten en de stand lezen

## Stand in v1

Alles staat aan; de tools voor lezen, maken en mail staan achter de flag `mcp.stijl` (false). De lijst van eigen documenten heeft geen scherm. Het bijwerken van de kopieën en de schakelaar zijn scripts.

## Wat anders moet dan in v1

- De afbakening besloot: de schil gaat mee, maar anders. In v2 krijgt elk van de drie portalen een eigen schil op gedeelde bouwstenen.
- knelpunt 16: Geen scherm voor de documenten in huisstijl
- knelpunt 17: Documenten verdwijnen nooit
- knelpunt 18: `via_claude` in de tabel zegt niets
- knelpunt 19: Twee velden van de mail vallen buiten de keuring
- knelpunt 20: Korte namen vallen buiten de inhoudskeuring
- knelpunt 21: De keuring leest bij elk verzoek alle klanten en leveranciers
- knelpunt 22: Routes op het portaal ongelijk
- knelpunt 23: De mail verwijst naar een vast adres voor het logo
- knelpunt 24: De regels worden bij elk verzoek van schijf gelezen

## Hangt af van

De koppeling voor agents (Milestone 6); Klanten voor de inhoudskeuring (Milestone 2).

## Open vragen

Of de huisstijl in v2 bij de schil blijft; de afbakening noemt alleen het menu, het thema en de offline-hulp.
