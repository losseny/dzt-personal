# Feature: Ketens vanzelf bijwerken uit mail

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Regels en ketens](../../../../v1/modules/command-kantoor-en-assistent/regels-en-ketens/regels-en-ketens.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 1)

## Wat de gebruiker kan

Een beantwoorde mailstap of een wachtstap met een antwoord van buiten gaat op Te bevestigen; de volgende stap wordt vanzelf huidig. Klaar in DZT Mail zet de todo's op dat gesprek op Done.

## Vervangt uit v1

- RGL-28 - Een beantwoorde mailstap gaat op Te bevestigen
- RGL-29 - Een wachtstap gaat op Te bevestigen bij een antwoord van buiten
- RGL-30 - De volgende stap vanzelf huidig
- RGL-31 - Klaar in DZT Mail zet de todo's op dat gesprek op Done

## Stand in v1

Alles staat uit of in de schaduw: `ketens.beantwoord`, `ketens.wacht`, `ketens.volgende` en `mail.klaar_todo` staan op false.

## Wat anders moet dan in v1

- De afbakening besloot: de ketens gaan mee, met de redenering van eis 1 (herzien op 21 december 2026, voorstel van Claude).
- knelpunt 9: De rondes schrijven niet allemaal even voorzichtig
- knelpunt 10: Hooguit vijf per ronde zonder volgorde
- knelpunt 11: Te bevestigen hangt aan mailgedrag
- knelpunt 16: Todo's en ketens in één bestand

## Hangt af van

DZT Mail (mail-kern en mail-naar-werk) en de todo's (vandaag-en-dag).

## Open vragen

De afbakening laat open dat er over de ketens nog anders kan worden beslist.
