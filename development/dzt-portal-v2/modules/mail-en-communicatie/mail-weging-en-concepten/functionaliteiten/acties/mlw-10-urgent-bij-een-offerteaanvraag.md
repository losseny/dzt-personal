# MLW-10 Urgent en hoge prioriteit bij een offerteaanvraag van een klant

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** herkent de actieronde een offerteaanvraag van een klant, dan krijgt de sales-todo prioriteit High en zet het systeem het gesprek voor elke editor in de bak todo met urgent. Daarnaast worden een prijsaanvraag en een concept-offerte als actie voorbereid.
- **Stand in v1:** achter de beleidssleutels `aanvraag`, `prijsaanvraag` en `offerteconcept` (`mail/acties.mjs:150`, `mail/acties.mjs:155`); `aanvraag` en `prijsaanvraag` beginnen op schaduw (`migraties/123-mail-offerteaanvraag.sql:7`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de bak wordt gezet voor elke gebruiker met de rol `editor` op de mailbox (`mail/acties.mjs:321-323`).
- **Schermen:** de bak en urgent in de lijst van mail-kern.
- **Routes, functie of taak:** `keurActies` (`mail/acties.mjs:147-155`); in `eenGesprek` (`mail/acties.mjs:294`, `mail/acties.mjs:319-328`).
- **Regels:** een aanvraag: soort sales en ofwel een regel met uitkomst `offerteaanvraag`, ofwel `herkenAanvraag` zegt ja (`mail/acties.mjs:148`, `mail/acties.mjs:294`). High alleen als `aanvraag` aan staat en niets tegenhoudt (`mail/acties.mjs:150`). De bak alleen over een rij van bron `ai` zonder Klaar en niet als die editor een afzenderregel voor deze afzender heeft (`mail/acties.mjs:321-325`). Daarna teruggelezen: stand `gedaan`, met code `mens_of_regel_koos` als niet elke editor urgent kreeg (`mail/acties.mjs:326-327`). Een automatische afzender krijgt geen urgent of offerteconcept (`mail/acties.mjs:184`).
- **Gegevens:** schrijft `mail_bak`, `mail_actie`; leest `mailbox_grants`, `mail_afzender_regels`.
- **Toets:** `mail/toets.mjs:1109`; `kantoor/toets-prijsaanvraag.mjs` (niet gelezen).
- **Zekerheid:** `[gecontroleerd]` voor `mail/acties.mjs`; wat `prijsaanvraag` en `offerteconcept` daarna doen staat in `kantoor/` en `offerte-uit-mail.mjs` (andere modules).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak aanvraag in `keurActies`, urgent in `eenGesprek` | `mail/acties.mjs:147`, `mail/acties.mjs:320` |
| `herkenAanvraag` | `kantoor/prijsaanvraag.mjs` |
