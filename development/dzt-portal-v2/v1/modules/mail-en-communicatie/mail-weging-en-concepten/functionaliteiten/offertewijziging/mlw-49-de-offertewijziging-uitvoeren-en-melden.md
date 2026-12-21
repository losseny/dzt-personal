# MLW-49 De offertewijziging uitvoeren en melden

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Sinds het besluit van Losseny van 21 december 2026 hoort `mail/offertewijziging.mjs` bij deze module. Deze beschrijving vervangt [MLN-36](../../../mail-naar-werk/functionaliteiten/offertewijziging/mln-36-de-offertewijziging-uitvoeren-en-melden.md).

- **Wat:** voor een geplande offertewijziging zet `voerWijzigingUit` beide concepten (MLW-48) in DZT Mail als voorstel; ze verschijnen in de conceptenstapel en pas de klik van de eigenaar zet ze in Gmail (`mail/offertewijziging.mjs:225-229`). Het Kantoor krijgt een melding met links naar beide concepten. Er wordt niets verstuurd: het bestand heeft geen verzendcode (`mail/offertewijziging.mjs:5-6`).
- **Stand in v1:** alleen als het beleid `offertewijziging` op `aan` staat; anders zet de uitvoerder de actie op `gepauzeerd` met code `beleid_niet_aan` (`mail/notion-todo.mjs:198-199`). De uitvoerder `voerActiesUit` (module mail-naar-werk, MLN-29) roept `voerWijzigingUit` aan (`mail/notion-todo.mjs:211-216`). `[gecontroleerd]`
- **Wie:** geen gebruiker. De concepten staan op naam van de actor van de actie (`a.actor`, `mail/offertewijziging.mjs:244`).
- **Schermen:** de concepten als voorstel met de bron "offertewijziging" in de stapel (`app.js:4609`, MLW-29); de melding van de secretaris in het Kantoor (module kantoor-motor).
- **Routes, functie of taak:** `voerWijzigingUit` (`mail/offertewijziging.mjs:230-249`), aangeroepen vanuit `voerActiesUit` (`mail/notion-todo.mjs:214-216`); `meldingWijziging` (`mail/offertewijziging.mjs:252-257`), aangeroepen in `meldRonde` van het Kantoor (`kantoor/motor.mjs:37`, `kantoor/motor.mjs:1143-1149`).
- **Regels:**
  - Het bericht-id komt uit het id van de actie (`mail/offertewijziging.mjs:231`).
  - Een dagbudget voor concepten: `DAG_MAX` = 50 per dag in `Europe/Amsterdam` (`mail/concepten-ai.mjs:22`, `mail/offertewijziging.mjs:234`). Is het op, dan blijft de actie `gepland` met code `budget_op` (`mail/offertewijziging.mjs:235`). De teller gaat omhoog voordat `stelVoor` draait, dus ook als die daarna mislukt (`mail/offertewijziging.mjs:236-238`).
  - Een fout in `stelVoor` geeft `gepland` met de code van de fout of `model` en telt als poging (`mail/offertewijziging.mjs:238`). Na `MAX_POGINGEN` pogingen zet de uitvoerder de actie op `mislukt` (`mail/notion-todo.mjs:217-218`).
  - Komt er geen van beide concepten, dan `mislukt` met de codes (hooguit 80 tekens) of `geen` (`mail/offertewijziging.mjs:239`).
  - Per concept: staat er in dat gesprek al een vers concept (`verseConcept`), dan geen tweede en code `klant_al_concept` of `leverancier_al_concept`. Voor de klant geldt het klantgesprek, voor de leverancier het inkoopgesprek (`mail/offertewijziging.mjs:232-233`, `mail/offertewijziging.mjs:243`, `mail/concepten.mjs:37`).
  - Elk concept via `maakAi` als allen beantwoorden; dat is idempotent per bronbericht en versie (`mail/offertewijziging.mjs:244`, `mail/concepten.mjs:258-263`). Daarna krijgt het concept de markering `voorstel = 'offertewijziging'` (`mail/offertewijziging.mjs:245`).
  - Het concept aan de klant wordt het doel van de actie, dat aan de leverancier de markering (`mail/offertewijziging.mjs:246`, `mail/notion-todo.mjs:218-219`). Met minstens één concept is de stand `gedaan` (`mail/offertewijziging.mjs:248`).
  - De melding: voor elke actie `offertewijziging` met stand `gedaan` van de laatste zeven dagen, één keer (vastgelegd in `kantoor_gemeld`) (`kantoor/motor.mjs:1144-1147`). Vaste tekst met alleen het onderwerp uit de mail, links `#concept/<id>` naar de concepten en de vraag ze te controleren en zelf te versturen; het bericht gaat van de secretaris aan de eigenaar (`mail/offertewijziging.mjs:251-256`).
- **Gegevens:** leest en schrijft `mail_weging_dag` (kolom `concepten`); leest `mail_drafts`; schrijft `mail_drafts` via `maakAi` en de kolom `voorstel` (`mail/offertewijziging.mjs:233-236`, `mail/offertewijziging.mjs:245`). De uitvoerder schrijft `mail_actie` (stand, code, doel, markering) (`mail/notion-todo.mjs:218-219`). De melding: `kantoor_gemeld` en het bericht van het Kantoor (`kantoor/motor.mjs:1146-1147`).
- **Toets:** `kantoor/toets-prijsaanvraag.mjs:399-426`: met het beleid aan wordt de actie `gepland`; de uitvoerder met een nep-model geeft `gedaan`, twee voorstellen `local_only`, Gmail wordt niet aangeroepen, een tweede ronde maakt geen tweede paar en de secretaris meldt het één keer.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voerWijzigingUit`, `meldingWijziging` | `mail/offertewijziging.mjs:230`, `mail/offertewijziging.mjs:252` |
| De tak in de uitvoerder | `mail/notion-todo.mjs:211-219` |
| De melding in het Kantoor | `kantoor/motor.mjs:1143-1149` |
| `maakAi` met `reply_all` | `mail/concepten.mjs:258` |
