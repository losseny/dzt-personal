# VND-08 Context en de kern per mail

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een mail op Open zegt de code wie het is (met rol), waarover, wat de ander zegt, waarom het telt en wat er al ligt. Wat de ander zegt, vat een klein model samen in één zin (de kern); die wordt gekeurd en bewaard.
- **Stand in v1:** aan; de kern alleen buiten de toets en met de flag `mail.weging` aan (`server.mjs:619`); beginwaarde `false` (`inventaris/vlaggen.md`, migratie `113-mail-weging.sql`).
- **Wie:** de eigenaar.
- **Schermen:** de stand en de zin op Open en op het startscherm.
- **Routes, functie of taak:** `mailContext` (`vandaag/context.mjs:87`), `afspraakOver` (`vandaag/context.mjs:53`), `wieMetRol` (`vandaag/context.mjs:74`), `kernPrompt` (`vandaag/context.mjs:109`), `keurKern` (`vandaag/context.mjs:124`), `leesKernBron` (`vandaag/context.mjs:143`), `kernNodig` (`vandaag/open.mjs:622`), `vulKernen` (`vandaag/open.mjs:645-668`). Aangesloten in `server.mjs:618-623`.
- **Regels:**
  - Nooit bij privé of een reis (`vandaag/open.mjs:578`, `vandaag/open.mjs:623-624`, `vandaag/context.mjs:150-152`).
  - Een kern alleen voor een gewogen zakelijk gesprek met rang 0 of 1, een antwoord op zijn eigen vraag of een geplande afspraak erover (`vandaag/open.mjs:622-626`).
  - Hooguit `KERN_DAG` = 40 per dag, één tegelijk; een fout geeft een half uur pauze (`vandaag/open.mjs:638`, `vandaag/open.mjs:652-666`). In het geheugen hooguit 500 (`vandaag/open.mjs:660`).
  - Bewaard in `open_kern` en geladen bij de eerste bouw; ouder dan 30 dagen wordt weggegooid (`server.mjs:621-623`).
  - De keuring: één of twee zinnen, 15 tot 240 tekens, geen code, link, bedrag, opmaak of groet, elk getal uit de mail (`vandaag/context.mjs:124-137`).
  - Al opgepakt: een afspraak van vandaag tot 14 dagen verder over hetzelfde onderwerp, minstens twee eigen woorden gelijk, die begint na het laatste inkomende bericht (`vandaag/context.mjs:42-67`).
  - Geld: een offerteaanvraag, een sales-todo, of een sales-weging bij een klant op het maildomein (`vandaag/open.mjs:579-585`).
  - Zonder kern: de eerste zinnen van het antwoord uit code, zonder link, adres of postcode (`vandaag/context.mjs:30-40`).
- **Gegevens:** `open_kern` (lezen, schrijven, opruimen); leest `mail_threads`, `mail_messages`, `mail_weging` (`vandaag/context.mjs:144-148`).
- **Toets:** `vandaag/toets.mjs:1313`.
- **Zekerheid:** `[gecontroleerd]`; de stand van `mail.weging` in productie is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mailContext`, `afspraakOver`, `wieMetRol`, `eersteZinnen` | `vandaag/context.mjs:34-104` |
| `kernPrompt`, `keurKern`, `leesKernBron` | `vandaag/context.mjs:109-159` |
| `kernNodig`, `vulKernen`, `KERN_DAG` | `vandaag/open.mjs:622-668` |
