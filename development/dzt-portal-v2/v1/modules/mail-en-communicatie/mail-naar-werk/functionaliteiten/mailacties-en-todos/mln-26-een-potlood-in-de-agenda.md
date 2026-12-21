# MLN-26 Een potlood in de agenda

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een afspraak uit een mail wordt één item onder voorbehoud in de agenda van de eigenaar van de mailbox, zonder genodigden, met wie er in de mail stond in de omschrijving.
- **Stand in v1:** achter het beleid van de actie (MLN-25) en alleen met de eigen toestemming voor de agenda (`mail/notion-todo.mjs:222-242`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde, in de agenda van de eerste editor (`mail/notion-todo.mjs:227-234`).
- **Schermen:** geen eigen scherm; Ongedaan in de werklijst (MLN-30).
- **Routes, functie of taak:** de tak `potlood` in `voerActiesUit` (`mail/notion-todo.mjs:222-255`); `potloodTekst` (`mail/notion-todo.mjs:39-47`).
- **Regels:**
  - Geen datum of een datum voor vandaag: `mislukt` met `voorbij` (`mail/notion-todo.mjs:237`).
  - Vlak voor het zetten opnieuw gekeurd: weg, privé, reclame, iets ongedaan gemaakt in het gesprek of een nieuwer bericht met een andere datum: `mislukt` met `niet_meer:<reden>` (`mail/notion-todo.mjs:225-238`).
  - Zonder toestemming stil wachten met code `geen_toestemming` (`mail/notion-todo.mjs:239-242`).
  - Claim met `aanmaak_gevraagd`; is hij intussen ongedaan, dan niets (`mail/notion-todo.mjs:243-244`).
  - Vaste markering = het actie-id: opnieuw proberen maakt geen tweede; teruglezen; zelf aangepast: code `al_aangepast` (`mail/notion-todo.mjs:224`, `mail/notion-todo.mjs:247-249`). Een fout: opnieuw tot vijf pogingen of een duidelijk nee (`mail/notion-todo.mjs:250-253`).
  - De omschrijving noemt de afzender, de zin, wie er nog meer in de mail staan en de link naar het gesprek (`mail/notion-todo.mjs:39-47`).
- **Gegevens:** schrijft `mail_actie`; leest `mail_threads`, `mailboxes`, `app_users`, `mail_weging`, `mail_bak`, `mail_messages`.
- **Toets:** `mail/toets.mjs:1943-2056`.
- **Zekerheid:** `[gecontroleerd]`. `maakPotlood` in `agenda.mjs` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `potlood`, `potloodTekst` | `mail/notion-todo.mjs:222`, `mail/notion-todo.mjs:39` |
