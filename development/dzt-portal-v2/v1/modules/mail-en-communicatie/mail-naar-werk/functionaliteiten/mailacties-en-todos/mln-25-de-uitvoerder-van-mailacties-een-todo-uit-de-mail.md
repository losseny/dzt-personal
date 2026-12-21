# MLN-25 De uitvoerder van mailacties: een todo uit de mail

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een geplande mailactie `todo` wordt een todo in Kleine to-do's, met de link naar het gesprek. Eerst zoeken (geen tweede), dan maken, dan teruglezen. Dezelfde ronde voert ook de andere soorten uit (MLN-26 tot en met MLN-29).
- **Stand in v1:** per actie achter het beleid van zijn sleutel in `mail_actie_beleid`: niet `aan` = `gepauzeerd`, niets geschreven (`mail/notion-todo.mjs:198-199`). Welke sleutels er zijn en hun beginwaarde hoort bij de module die de acties plant (mail-weging-en-concepten). Zonder Notion-sleutel blijven todo's gepland (`mail/notion-todo.mjs:190-192`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde. De actor is de eerste editor van de mailbox (`mail/notion-todo.mjs:189`).
- **Schermen:** geen eigen scherm; de stand van de actie toont de werklijst (mail-kern).
- **Routes, functie of taak:** `voerActiesUit` (`mail/notion-todo.mjs:186-349`), aangeroepen in de taak `mail-weging` na `actieRonde` (`server.mjs:1896`, `server.mjs:1905`); `zoekTodo` (`mail/notion-todo.mjs:72-77`); `todoProps` (`mail/notion-todo.mjs:79-90`).
- **Regels:**
  - Per tik hooguit drie geplande acties, oudste eerst; een potlood dat op toestemming wacht houdt niets op; acties `urgent`, `prijsaanvraag` en `planblok` horen bij een andere uitvoerder (`mail/notion-todo.mjs:35`, `mail/notion-todo.mjs:187-191`).
  - Een todo vraagt een gespreks-id in de vorm van Gmail; anders `mislukt` met `thread_vorm`; een onbekende soort: `onbekende_actie` (`mail/notion-todo.mjs:307`).
  - Eerst zoeken op het Gmail-gesprek: onze todo (Notes bevat het actie-id) = `gedaan`; een todo van een ander = `overgeslagen` met `stond_er_al`; vanuit de werklijst telt een gearchiveerde todo van een ander niet (`mail/notion-todo.mjs:310-321`, `mail/notion-todo.mjs:72-77`).
  - Akkoord na Ongedaan vanuit de werklijst: dezelfde todo terug van `Archived` naar `Inbox` en teruglezen (`mail/notion-todo.mjs:313-319`).
  - `aanmaak_gevraagd` gaat aan voor het maken; ging het verzoek de deur uit met een onzekere uitkomst en vindt de volgende ronde niets, dan `onbekend` en nooit opnieuw maken (`mail/notion-todo.mjs:8-9`, `mail/notion-todo.mjs:322-326`).
  - Intussen ongedaan gemaakt: niets maken (`mail/notion-todo.mjs:323-324`).
  - Velden: Name, Status `Inbox`, Type `task`, Source `Gmail`, Domain, Due Date, Priority, Gmail Thread ID, Source URL, Notes = het actie-id; geen inhoud op de pagina (`mail/notion-todo.mjs:79-90`).
  - Een 4xx (behalve 429) is een duidelijk nee: `mislukt`; anders zoekt de volgende ronde (`mail/notion-todo.mjs:328-332`). Na het maken teruglezen; een andere Priority: `gedaan` met code `prioriteit_anders` (`mail/notion-todo.mjs:333-336`).
  - Een fout bij lezen of onzekere uitkomst: opnieuw, tot vijf pogingen (`mail/notion-todo.mjs:35`, `mail/notion-todo.mjs:338-343`).
  - In het log alleen ids en codes (`mail/notion-todo.mjs:15`, `server.mjs:1906`).
- **Gegevens:** schrijft `mail_actie`; leest `mail_actie`, `mail_threads`, `mailbox_grants`, `mail_actie_beleid`; schrijft en leest de todo via `notionTodo` (tabel `todo` of Notion, MLN-32).
- **Toets:** `mail/toets.mjs:871-891`, `mail/toets.mjs:1223-1288`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voerActiesUit` (tak todo) | `mail/notion-todo.mjs:308` |
| `zoekTodo`, `todoProps` | `mail/notion-todo.mjs:72`, `mail/notion-todo.mjs:79` |
