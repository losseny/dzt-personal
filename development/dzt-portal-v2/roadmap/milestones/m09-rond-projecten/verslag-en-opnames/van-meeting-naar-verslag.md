# Feature: Van meeting naar verslag

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Verslag en opnames](../../../../v1/modules/werk/verslag-en-opnames/verslag-en-opnames.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Van een meeting bij een klant maakt het systeem een verslag in huisstijl op de klantkaart, bij het project als dat er is. De actiepunten worden projecttaken en er staat een recap-mail aan de deelnemers klaar als voorstel. Een ronde maakt wat nog ontbreekt en probeert opnieuw bij een fout; oude verslagen krijgen met een script alsnog een webversie.

## Vervangt uit v1

- VSL-04 - Het verslag op de klantkaart
- VSL-05 - Actiepunten als projecttaak
- VSL-06 - De recap-mail als voorstel
- VSL-07 - De verslagronde: wachten, herkansen, fout
- VSL-08 - Webversie voor oude verslagen

## Stand in v1

Achter de flag `verslag` (beginwaarde aan). De webversie voor oude verslagen is een script dat met de hand start.

## Wat anders moet dan in v1

- De afbakening besloot: Verslag en opnames gaat mee zoals het is, in het algemene portaal. Op 21 december 2026 herzien: ook de Wispr-lezer, de stemnotities en de idee-recorder gaan mee.
- knelpunt 1: Twee schrijvers van projecttaken uit dezelfde dossierstappen, met verschillende regels
- knelpunt 3: De stand van het verslag is nergens te zien
- knelpunt 7: Het verslag hangt aan de agenda
- knelpunt 8: Dezelfde PDF geeft geen tweede document, maar ook geen id
- knelpunt 19: Vaste paden en Windows
- knelpunt 21: Twee versies van het verslag naast elkaar

## Hangt af van

Wispr-meetings als klantnotitie (deze module), Projecttaken (Projecten, milestone 2), Klanten en Mijn DZT voor het document (milestones 2 en 10), DZT Mail voor het voorstel (milestone 13) en de agenda (milestone 15).

## Open vragen

Geen.
