# VND-02 Te doen: ontdubbelen en de rang Nu, Vandaag, zonder datum, Later

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit ketenstappen, todo's, werkitems uit de werklijst en vragen in de mail maakt de code één lijst. Wat over hetzelfde Gmail-gesprek gaat, staat er één keer. Elke rij krijgt een rang (Nu, Vandaag, zonder datum, Later) met een reden in één zin en een grijze regel met de stand.
- **Stand in v1:** aan, regel zonder AI (`vandaag/open.mjs:55-156`).
- **Wie:** de eigenaar, via [VND-01](vnd-01-de-lijst-open-opbouwen-op-de-server.md).
- **Schermen:** geen eigen scherm; de uitkomst staat in de groepen van Open.
- **Routes, functie of taak:** `teDoen` (`vandaag/open.mjs:55`), aangeroepen in `bouwOpen` (`vandaag/open.mjs:571-572`).
- **Regels:**
  - Per gesprek één rij; de keten wint de titel, dan todo, dan werk, dan mail; de vroegste datum telt (`vandaag/open.mjs:62-75`). Een tweede werkitem op hetzelfde gesprek is dezelfde zaak (`vandaag/open.mjs:64-66`).
  - Een afspraak waarvan de dag voorbij is, staat er niet op (`vandaag/open.mjs:100`). Een automatische afzender (`noreply`) is nooit urgent (`vandaag/open.mjs:104`, `vandaag/open.mjs:112`).
  - Nu (rang 0) alleen met een reden: terug gevraagd op die dag, urgent (ook een eigen keuze voor urgent in DZT Mail tot er een nieuwer bericht komt), mail kwam niet aan, een vraag van het team, tickets of een reis (`vandaag/open.mjs:81`, `vandaag/open.mjs:85`, `vandaag/open.mjs:140-142`).
  - Een nieuwe offerteaanvraag is Nu zolang het laatste bericht van buiten hooguit twee werkdagen oud is (`vandaag/open.mjs:137-139`).
  - Daarna Vandaag (status Today, datum vandaag of verlopen), zonder datum, Later (`vandaag/open.mjs:142-143`).
  - Wat niet meer Nu maakt, staat in `ook`: offerteaanvraag, was voor, prioriteit hoog, stilte van een klantzaak vanaf 5 werkdagen, wie hoeveel werkdagen wacht, eerdere mails van dezelfde afzender (`vandaag/open.mjs:109-111`, `vandaag/open.mjs:145-149`).
  - Beantwoord: een Doen-item dat al beantwoord is zonder nieuwer bericht, of een todo in een gesprek waarin de eigenaar als laatste schreef (`vandaag/open.mjs:84`, `vandaag/open.mjs:135`).
  - Volgorde binnen een rang: urgent of High, wie het langst wacht, de datum het dichtst bij vandaag, de titel (`vandaag/open.mjs:151-155`).
  - Een vraag over tickets of een reis wordt herkend aan een woordenlijst `REIS_VRAAG` (`vandaag/open.mjs:33`); het team aan het maildomein (`vandaag/open.mjs:34`, namen niet overgenomen).
- **Gegevens:** geen eigen tabel; rust uit `open_rust` (zie [VND-10](vnd-10-herinner-me-en-later.md)).
- **Toets:** `vandaag/toets.mjs:72`, `vandaag/toets.mjs:106`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `teDoen`, `neem`, `mens`, `afVan`, `aanvraag`, `urgentVan` | `vandaag/open.mjs:55-88` |
| `werkdagen`, `REIS_VRAAG`, `isTeam` | `vandaag/open.mjs:28`, `vandaag/open.mjs:33-34` |
