# MLW-12 De offertetodo heropenen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** komt er een nieuw bericht van de klant over dezelfde open offerte, dan legt de actieronde vast dat de todo op dat gesprek terug moet naar Today met prioriteit High. Het uitvoeren staat in `mail/notion-todo.mjs` (module mail-naar-werk).
- **Stand in v1:** achter de beleidssleutel `offertetodo` (`mail/acties.mjs:195`), beginwaarde schaduw (`migraties/606-offertewijziging.sql:11`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `keurHeropen` (`mail/acties.mjs:192-198`), aangeroepen in `eenGesprek` (`mail/acties.mjs:306`).
- **Regels:** alleen bij dezelfde offerte: een open gekoppelde offerte, een open offertenummer van minstens zes tekens in onderwerp of tekst, of een salesgesprek zonder akkoord of afwijzing (`mail/acties.mjs:231-236`); niet van een leverancier of van het eigen domein (`mail/acties.mjs:193`); niet bij privé, reclame, een automatische of onbekende afzender (`mail/acties.mjs:194-195`). Eén keer per bericht (id `mailactie:heropen:<bericht>`, `mail/acties.mjs:196`). Buiten het dagplafond (`mail/acties.mjs:313`).
- **Gegevens:** schrijft `mail_actie`; leest `offerte`.
- **Toets:** `kantoor/toets-prijsaanvraag.mjs` laadt `keurHeropen` (`kantoor/toets-prijsaanvraag.mjs:93`) en toetst het direct: alleen bij dezelfde offerte, nooit van een leverancier of een collega, privé geeft reden `prive` (`kantoor/toets-prijsaanvraag.mjs:127-131`); tegen de database legt de ronde de actie `heropen` per bericht in de schaduw vast (`kantoor/toets-prijsaanvraag.mjs:380`). Ook `scripts/droogloop-offertewijziging.mjs` gebruikt `keurHeropen` (`scripts/droogloop-offertewijziging.mjs:6`).
- **Zekerheid:** `[gecontroleerd]` voor de keuring.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurHeropen`, `zelfde_offerte` in de query | `mail/acties.mjs:192`, `mail/acties.mjs:233` |
