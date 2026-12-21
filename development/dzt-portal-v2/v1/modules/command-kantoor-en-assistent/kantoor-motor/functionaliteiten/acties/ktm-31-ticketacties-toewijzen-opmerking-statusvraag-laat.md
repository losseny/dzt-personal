# KTM-31 Ticketacties: toewijzen, opmerking, statusvraag en laat

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na Ja wijst het Kantoor een ticket toe aan een van drie vaste collega's, zet een interne opmerking op een ticket, zet een mailconcept klaar waarin een collega om de stand van een ticket wordt gevraagd, of laat een ticket 30 dagen rusten.
- **Stand in v1:** aan. Met `werk.schrijver` aan (beginwaarde false, `migraties/1091-werk-schrijver.sql:6`) gaat toewijzen en de opmerking naar DZT Service via de werk-routes, anders naar Linear (`kantoor/motor.mjs:788-805`, `kantoor/motor.mjs:41-42`). `[gecontroleerd]`
- **Wie:** voorgesteld door support, projectleider of Chief (`kantoor/kern.mjs:453-459`), of door de code bij een rij van Open; Ja van de eigenaar.
- **Schermen:** het voorstel in het gesprek; de statusvraag toont de mail vooraf (`kantoor/motor.mjs:1001-1010`).
- **Routes, functie of taak:** `doeZelf` takken `toewijzen` en `comment` (`kantoor/motor.mjs:788-805`), `statusvraag` (`kantoor/motor.mjs:767-777`), `laat` (`kantoor/motor.mjs:662-666`); `wijsToe`, `reageer`, `isIntern`, `statusDoel` (`kantoor/linear.mjs:35-76`, `kantoor/linear.mjs:188-196`); `wijsToeWerk`, `reageerWerk`, `statusDoelWerk`, `werkVan` (`kantoor/linear.mjs:210-248`); `vraagStatus`, `statusMail` (`kantoor/motor.mjs:464-473`).
- **Regels:** alleen op een ticket uit de context (`kantoor/kern.mjs:592-593`, `kantoor/kern.mjs:601-602`). Toewijzen in de keuring alleen aan twee van de drie collega's, bij Aanpassen aan alle drie (`kantoor/kern.mjs:605`, `kantoor/kern.mjs:687`, `kantoor/kern.mjs:730-734`); de adressen staan hard in `COLLEGAS` (namen en adressen niet overgenomen, `kantoor/linear.mjs:13`). In Linear: eerst lezen, alleen op een intern ticket (geen spoor van Asks, een klant of een koppeling), de derde collega alleen in team Service, dan schrijven en teruglezen (`kantoor/linear.mjs:35-62`, `kantoor/linear.mjs:65-76`). In Service: via `PUT /api/werk/:id` en `POST /api/werk/:id/opmerking` met de eigenaar als ik, nooit een status, nooit een taak uit Linear (`kantoor/linear.mjs:199-239`). Opmerking hooguit `MAX_COMMENT` = 1000 tekens met de getallentoets (`kantoor/kern.mjs:466`, `kantoor/kern.mjs:608-610`). Statusvraag: ontvanger is de gekozen collega of wie het ticket heeft; aan het ticket verandert niets; extra tekst hooguit 400; vaste sleutel per opdracht en tekst (`kantoor/kern.mjs:591-599`, `kantoor/linear.mjs:188-196`, `kantoor/motor.mjs:464-470`). Na een geslaagde schrijfactie rust het ticket 7 dagen in `linear_stil`, in een savepoint (`kantoor/motor.mjs:553-559`, `kantoor/motor.mjs:771`, `kantoor/motor.mjs:798`). Laat schrijft alleen `linear_stil`, nooit Done of Canceled (`kantoor/motor.mjs:661-666`).
- **Gegevens:** schrijft `linear_stil`; via Linear of DZT Service het ticket (`werkitem`); leest `werkitem`, `werk_alias`, `gebruiker`; via DZT Mail een concept.
- **Toets:** `kantoor/toets.mjs:219`, `kantoor/toets.mjs:263`, `kantoor/toets.mjs:963`, `kantoor/toets.mjs:1853`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wijsToe`, `reageer`, `isIntern`, `wijsToeWerk`, `reageerWerk`, `statusDoelWerk`, `vraagStatus`, `rustNa`, `doelVan` | `kantoor/linear.mjs:43`, `kantoor/linear.mjs:65`, `kantoor/linear.mjs:35`, `kantoor/linear.mjs:222`, `kantoor/linear.mjs:234`, `kantoor/linear.mjs:242`, `kantoor/motor.mjs:464`, `kantoor/motor.mjs:556`, `kantoor/motor.mjs:42` |
