# MLW-26 De keuring en de context van een AI-concept

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een antwoordconcept krijgt het gesprek, stijlvoorbeelden, de eigen bedrijfsgegevens, wat DZT over het gekoppelde project weet en bij een afspraak vrije momenten uit de agenda. De code keurt de tekst daarna: geen verzonnen bedrag, getal, link, tijd, weekdag of datum. Open plekken staan er als korte vakken in vierkante haken.
- **Stand in v1:** aan in elke AI-conceptweg (MLW-21, MLW-22, MLW-24; ook Pas aan, MLW-31). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; de open vakken worden in de stapel gemarkeerd (MLW-29).
- **Routes, functie of taak:** `conceptPrompt` (`mail/concepten-ai.mjs:82-129`), `keurConcept` (`mail/concepten-ai.mjs:153-186`), `bedrijfsblok` (`mail/concepten-ai.mjs:74-80`), `dztContext` (`mail/concepten-ai.mjs:265-273`), `momentenVoor` (`mail/concepten-ai.mjs:45-55`), `momentenOpDag` (`mail/concepten-ai.mjs:58-64`), in `schrijf` (`mail/concepten-ai.mjs:275-333`).
- **Regels:**
  - Context: de laatste vier berichten, elk hooguit 2000 tekens (`mail/concepten-ai.mjs:276-277`); hooguit twee stijlvoorbeelden uit eigen mail in dit gesprek of aan dezelfde afzender, nooit uit een privégesprek (`mail/concepten-ai.mjs:278-285`); de bedrijfsgegevens uit de instelling `bedrijf`, het IBAN alleen als er letterlijk om bankgegevens gevraagd wordt (`mail/concepten-ai.mjs:70-80`, `mail/concepten-ai.mjs:289-293`); het gekoppelde project met klant en offertes, nooit bedragen of marges, hooguit 2000 tekens (`mail/concepten-ai.mjs:264-273`).
  - Afspraak: bij een open afspraakitem drie vrije momenten van een uur met een half uur marge, bewaard bij het item (`mail/concepten-ai.mjs:26-28`, `mail/concepten-ai.mjs:45-55`). Noemt de afzender zelf een vaste datum (potlood of een datum in de zin), dan alleen die bevestigen en hooguit één vrij moment op die dag (`mail/concepten-ai.mjs:299-311`, `mail/concepten-ai.mjs:116-120`). Kwamen er intussen andere momenten bij het item, dan wordt het concept niet bewaard (`mail/concepten-ai.mjs:319-324`). Het commentaar noemt de waarden voor de momenten een aanname die de eigenaar nog niet koos (`mail/concepten-ai.mjs:27`).
  - Keuring: `concept: false` met een reden uit een vaste lijst (`mail/concepten-ai.mjs:157`); lengte 20 tot 3000 tekens (`mail/concepten-ai.mjs:159`); een bedrag of een getal van drie of meer cijfers alleen als het in de bron staat (`mail/concepten-ai.mjs:161-162`); een link of adres alleen uit de bron (`mail/concepten-ai.mjs:163`); tijden, weekdagen en datums alleen uit de toegestane momenten of de nieuwe tekst van het gesprek (`mail/concepten-ai.mjs:164-184`). De instructie en de DZT-context tellen als bron (`mail/concepten-ai.mjs:295-296`).
  - Elke poging wordt vastgelegd per gesprek en versie met de uitkomst (`mail/concepten-ai.mjs:327`).
- **Gegevens:** leest `mail_messages`, `mail_weging`, `app_users`, `instelling`, `mail_thread_projects`, `project`, `klant`, `offerte`, `mail_werkitem`, `mail_actie`, `gebruiker`; schrijft `mail_werkitem.momenten`, `mail_concept_poging`.
- **Toets:** `mail/toets.mjs:1555`, `mail/toets.mjs:1635`, `mail/toets.mjs:1718`.
- **Zekerheid:** `[gecontroleerd]`. `vrijeMomenten` staat in `agenda.mjs` en is hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `conceptPrompt`, `keurConcept`, `schrijf` | `mail/concepten-ai.mjs:82`, `mail/concepten-ai.mjs:153`, `mail/concepten-ai.mjs:275` |
| `bedrijfsblok`, `dztContext`, `momentenVoor`, `AFSPRAAK` | `mail/concepten-ai.mjs:74`, `mail/concepten-ai.mjs:265`, `mail/concepten-ai.mjs:45`, `mail/concepten-ai.mjs:28` |
