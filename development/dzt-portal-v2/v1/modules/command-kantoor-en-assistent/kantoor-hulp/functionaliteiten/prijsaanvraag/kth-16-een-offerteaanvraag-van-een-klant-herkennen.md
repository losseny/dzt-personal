# KTH-16 Een offerteaanvraag van een klant herkennen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vaste regels bovenop de weging van DZT Mail bepalen of een gesprek een offerteaanvraag van een klant is. Twijfel is nee. DZT Mail maakt er de mailacties `aanvraag` en `prijsaanvraag` van.
- **Stand in v1:** de functie staat aan; wat er met de uitkomst gebeurt, hangt af van het beleid van de mailacties (`aanvraag` en `prijsaanvraag`, beginwaarde `schaduw`, `migraties/123-mail-offerteaanvraag.sql:7`, module mail). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `herkenAanvraag` (`kantoor/prijsaanvraag.mjs:39-54`), aangeroepen door `mail/acties.mjs:257` en `mail/acties.mjs:293-294` (module mail).
- **Regels:**
  - De klant begon het gesprek: het eerste echte bericht is niet van het eigen domein (`kantoor/prijsaanvraag.mjs:42`).
  - Het nieuwste inkomende bericht komt van hetzelfde domein als het eerste en niet van het eigen domein (`kantoor/prijsaanvraag.mjs:44-45`).
  - Niet van een leverancier uit `LEVERANCIERS` (`kantoor/prijsaanvraag.mjs:46`).
  - Bewijs van de weging en onderwerp vragen om een offerte of prijs en zijn geen introductie (`VRAAGT`, `INTRO`, `kantoor/prijsaanvraag.mjs:29-30`, `kantoor/prijsaanvraag.mjs:47-48`).
  - Het nieuwe deel stuurt geen offerte mee (`STUURT`, `kantoor/prijsaanvraag.mjs:32`, `kantoor/prijsaanvraag.mjs:50`) en noemt geen bedrag (`kantoor/prijsaanvraag.mjs:51`).
  - DZT noemde in het gesprek nog geen bedrag (`kantoor/prijsaanvraag.mjs:52`).
  - Een mailregel met de uitkomst `offerteaanvraag` geldt ook als herkenning (`mail/acties.mjs:293-294`).
- **Gegevens:** geen; werkt op de berichten die de aanroeper meegeeft.
- **Toets:** `kantoor/toets-prijsaanvraag.mjs:33-56`, `kantoor/toets-prijsaanvraag.mjs:133-214`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herkenAanvraag`, `VRAAGT`, `INTRO`, `STUURT` | `kantoor/prijsaanvraag.mjs:39`, `kantoor/prijsaanvraag.mjs:29-32` |
| Aanroep in DZT Mail | `mail/acties.mjs:257`, `mail/acties.mjs:294` |
