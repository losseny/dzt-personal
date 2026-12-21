# VND-05 De groepen van Open

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de rijen worden verdeeld over vaste groepen met de woorden van de eigenaar. Lege groepen vallen weg; twee groepen staan ingeklapt.
- **Stand in v1:** aan (`vandaag/open.mjs:225-268`).
- **Wie:** de eigenaar, via [VND-01](vnd-01-de-lijst-open-opbouwen-op-de-server.md).
- **Schermen:** Open in Command, het blad van het startscherm, de Home van het portaal (via `?kort`).
- **Routes, functie of taak:** `openGroepen` (`vandaag/open.mjs:225`), de vorm per rij `rijVorm` (`vandaag/open.mjs:324-345`).
- **Regels:**
  - Groepen in deze volgorde: Mails beantwoorden; Taken en stappen (Nu eerst, dan offertedossiers met iets vandaag, de rest, dan deals); Signalen; Nieuw van een klant; Tickets, stil; Uren en facturen; Je wacht op (ingeklapt); Ter info (ingeklapt) (`vandaag/open.mjs:251-267`).
  - Een mail is ook een Beantwoorden-stap van een keten, een antwoord- of afspraakitem en een stille klantzaak (`vandaag/open.mjs:228`).
  - Deals op prioriteit, dan waarde, dan het langst stil (`vandaag/open.mjs:246-247`).
  - Je wacht op: vanaf `WACHT_OPEN` = 5 werkdagen, niet als het gesprek al een rij is (`vandaag/open.mjs:226`, `vandaag/open.mjs:249-264`).
  - De stand van een zaak: eerst wat er gevraagd wordt (de kern, de samenvatting of de vraag; nooit een samenvatting die een link is), dan de reden, `ook`, al opgepakt, de stap, beantwoord, concept klaar en wie (`vandaag/open.mjs:237-243`).
  - Een mailrij heet naar het onderwerp zonder Re of Fw (`vandaag/open.mjs:241-242`).
  - Per rij gaan alleen id, soort, titel, stand, zin, rang, veeg, ids en vlaggen naar de browser, nooit de mailkaart (`vandaag/open.mjs:323-345`, `vandaag/open.mjs:298-309`).
  - De veeg op een zaak: Klaar of Bevestig met de handelingen afvinken, mail-klaar en todo-klaar; uren, ritten, deals en dossiers vegen niet (`vandaag/open.mjs:270-284`, `vandaag/open.mjs:343-344`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:713`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `openGroepen`, `zaak` | `vandaag/open.mjs:225-268` |
| `veegVan`, `zaakId`, `zaakIds`, `zaakVlag`, `zaakZin`, `rijVorm` | `vandaag/open.mjs:274-345` |
