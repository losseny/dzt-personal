# OFF-28 De koppeling van een import wijzigen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een geïmporteerde offerte achteraf de klant en de kans wijzigen, of de import verwijderen zolang er niets aan hangt. De PDF
  verandert niet. Het detail toont of de import zelf koppelde en waarop.
- **Stand in v1:** aan (`sales.mjs:834-852`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:837`).
- **Schermen:** knop Wijzig koppeling in het detail van een import (`sales/schermen.js:948-953`) en Wijzig op de kaart na het importeren
  (`sales/schermen.js:427-436`); beide openen `koppelingForm` met Opslaan en Verwijder import (`sales/schermen.js:377-398`).
- **Routes, functie of taak:** `POST /api/offertes/:id/koppeling` (`sales.mjs:836`); verwijderen via `DELETE /api/offertes/:id` (OFF-24).
- **Regels:** alleen bij een import (`sales.mjs:839`). Een klant is nodig en moet actief zijn (`sales.mjs:840`, `sales.mjs:847`). Een kans moet
  uit de lijst komen (`sales.mjs:841-842`). Een andere klant kan niet als er een project aan hangt (`sales.mjs:843`). Bij een andere klant gaat
  de kans van de vorige klant eraf, tenzij een andere kans is gekozen (`sales.mjs:844-846`). Audit `offerte.koppeling` met de oude en nieuwe
  klant (`sales.mjs:850`). Of verwijderen kan, zegt `hangtAan`: een project, eerdere versies, mail via het systeem of een klaarstaand concept,
  een factuur of een offertedossier (`sales.mjs:646-658`). Het detail toont de reden van automatisch koppelen alleen als de laatste
  audit de import zelf is (`sales.mjs:712-715`).
- **Gegevens:** schrijft `offerte` (`klant_id`, `notion_deal_id`, `deal_id`); leest `deal`, `offerte_mail`, `factuur`, `offerte_inkoop`, `audit_event`.
- **Toets:** `toets-offerteimport.mjs:285-361`, `toets.mjs` (de route in de rechtenlijst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/koppeling'`, `hangtAan` | `sales.mjs:836`, `sales.mjs:646` |
| `koppelingForm`, `koppelReden` | `sales/schermen.js:377`, `sales/schermen.js:370` |
