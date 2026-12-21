# Feature: Voorstellen met Ja, Aanpassen of Nee

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-motor](../../../../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 9); [assistent](../../../assistent.md)

## Wat de gebruiker kan

De eigenaar beantwoordt een voorstel met Ja, Aanpassen of Nee; pas na Ja voert het portaal de actie uit. Het gaat om acties op tickets, mailconcepten, ketenstappen, deals en de rijen van Open. Chief zet ook werk uit bij het team, zonder Ja.

## Vervangt uit v1

- KTM-15 - Ja, Aanpassen of Nee op een voorstel
- KTM-16 - Chief zet werk uit bij het team
- KTM-31 - Ticketacties: toewijzen, opmerking, statusvraag en laat
- KTM-32 - Mailconcepten: opvolgen, betaalherinnering en taakmail
- KTM-33 - Ketenacties: afvinken en nieuwe stap
- KTM-34 - Dealacties: volgende stap en opvolgconcept
- KTM-35 - Acties op Open: klaar, todo, rust, plan in, herinnering en doorzetten

## Stand in v1

Aan. Ticketacties gaan naar Service of Linear volgens `werk.schrijver`; dealacties via `cc.opvolgen` (uit).

## Wat anders moet dan in v1

- De afbakening besloot: het Kantoor gaat mee, maar anders. De admin-agent volgt het Kantoor met Chief op (eis 9).
- knelpunt 3: Lijsten van collega's verschillen per plek
- knelpunt 5: Linear-namen voor Service-tickets
- knelpunt 11: Uitkomst in Gmail voor de commit

## Hangt af van

Werk (tickets), DZT Mail (concepten), regels-en-ketens, Sales (deals) en Open (vandaag-en-dag).

## Open vragen

Wat de admin-agent zelf mag en waarvoor een Ja nodig is: later te bepalen (assistent, open vraag 3).
