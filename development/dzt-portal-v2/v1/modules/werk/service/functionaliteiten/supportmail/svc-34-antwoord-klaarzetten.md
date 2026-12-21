# SVC-34 Antwoord klaarzetten

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de collega typt zelf een antwoord; DZT zet één Gmail-concept in de supportmailbox, in het gesprek van het ticket, aan de klantafzender met het groepsadres in Cc. Versturen doet een mens in Gmail.
- **Stand in v1:** achter de flag `werk.antwoord`, beginwaarde false (`migraties/1128-werk-antwoord.sql:17-19`) en `werk.schrijver` (`werk/support.mjs:301`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`werk/support.mjs:275`).
- **Schermen:** de knop Antwoord klaarzetten in het detail, met het blad (`werk/scherm.js:1041`, `werk/scherm.js:1619-1628`).
- **Routes, functie of taak:** `POST /api/werk/:id/antwoord` (`werk/support.mjs:300-326`); de stand voor het detail `antwoordStand` (`werk/support.mjs:274-280`, `werk/routes.mjs:402`); Gmail via `gmail.supportConcept` (niet gelezen).
- **Regels:** tekst 1 tot 20000 tekens (`werk/support.mjs:302`). Zonder gekoppelde supportmailbox, zonder gesprek of zonder klantmail in het gesprek: 409 (`werk/support.mjs:304-307`). Het gesprek is dat met de laatste klantmail; de ontvanger komt uit dat gesprek, nooit uit invoer (`werk/support.mjs:254-264`). Onderwerp met "Re:" en de ticketsleutel tussen haken (`werk/support.mjs:267-271`). In-Reply-To en References uit de laatste klantmail, met de handtekening van de collega (`werk/support.mjs:313-316`). Hooguit één open concept per ticket: staat het vorige nog in Gmail, dan 409 (`werk/support.mjs:308-312`, `migraties/1128-werk-antwoord.sql:15`). Een fout van Gmail geeft 502 met de vraag in de mailbox te kijken (`werk/support.mjs:318-319`). Een gebeurtenis "concept klaargezet" in het werklog en audit `werkitem.antwoordconcept` (`werk/support.mjs:322-324`).
- **Gegevens:** schrijft `werk_antwoord`, `werkbericht`; leest `werk_mail`, `support_bericht`, `mailboxes`.
- **Toets:** `werk/toets-a.mjs` (antwoord als concept, nooit versturen, één open concept).
- **Zekerheid:** `[gecontroleerd]`; `supportConcept` en `bouwBericht` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/antwoord'`, `gesprekVan`, `antwoordOnderwerp`, `antwoordStand` | `werk/support.mjs:300`, `werk/support.mjs:254`, `werk/support.mjs:267`, `werk/support.mjs:274` |
| `antwoordBlad` | `werk/scherm.js:1619` |
