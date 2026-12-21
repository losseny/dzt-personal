# PUI-41 Licenties uit de mail lezen: de licentieronde

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur zoekt de server in de Gmail van de eigenaar het Milestone Care Plus Agreement en de Milestone Reseller Quote (PDF), leest de velden met een vaste parser en legt per SLC een licentierij vast.
- **Stand in v1:** aan; geen vlag in de ronde (`server.mjs:2374-2384`, `licentie/licentie.mjs:236-259`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de Gmail van de eigenaar (`server.mjs:2375-2376`, `server.mjs:2381`).
- **Schermen:** geen scherm; de uitkomst staat in het overzicht (PUI-45) en op de projectpagina (PUI-47).
- **Routes, functie of taak:** taak `licentie`, elke `3600e3` ms (`server.mjs:2374`), soort `regel` (`achtergrond.mjs:47`); `licentieRonde` (`licentie/licentie.mjs:236-259`), `leesBericht` (`licentie/licentie.mjs:208-229`), `leesAgreement` (`licentie/licentie.mjs:44-56`), `leesResellerQuote` (`licentie/licentie.mjs:79-89`).
- **Regels:**
  - Twee vaste zoekvragen, elk hooguit 100 berichten, vanaf 1 januari 2026 (`licentie/licentie.mjs:29`, `licentie/licentie.mjs:35`, `licentie/licentie.mjs:237`). De afzenders staan vast in de code (adres niet overgenomen, `licentie/licentie.mjs:28`, `licentie/licentie.mjs:34`).
  - Hooguit 20 nieuwe berichten per ronde, de oudste eerst; een bericht dat eerder mislukte gaat achteraan; die telling staat alleen in het geheugen van het proces en hooguit 500 berichten (`licentie/licentie.mjs:30`, `licentie/licentie.mjs:231-240`, `licentie/licentie.mjs:253-254`).
  - Elk gelezen bericht komt met een code in `licentie_bericht` en wordt niet opnieuw gelezen; een fout niet, die komt een volgende ronde terug (`licentie/licentie.mjs:238`, `licentie/licentie.mjs:252-255`).
  - Agreement: per regel SLC, product, maanden, aantal, Care van en tot (Amerikaanse datum) en de licentiehouder; niet herkend is de code `agreement_onleesbaar` (`licentie/licentie.mjs:40-56`, `licentie/licentie.mjs:218-221`).
  - Quote: alleen SLC, product, aantal en de eindklant, nooit datums of prijzen; een quote met meer of geen SLC wordt overgeslagen met een code (`licentie/licentie.mjs:74-89`, `licentie/licentie.mjs:223-227`).
  - De PDF wordt niet bewaard en gaat nooit naar een model (commentaar `licentie/licentie.mjs:6-7`); de tekst komt uit `pdfTekst` (`server.mjs:2381`).
  - De DKIM-controle `dkimPast` bestaat maar weigert nog niets (`licentie/licentie.mjs:200-203`, `licentie/licentie.mjs:213`).
  - Per regel koppelen (PUI-42), bewaren (PUI-43) en voor een agreement eventueel vanzelf binnen (PUI-44) (`licentie/licentie.mjs:248-251`).
  - Het log noemt alleen aantallen (`server.mjs:2382`).
- **Gegevens:** schrijft `licentie`, `licentie_bericht`, `audit_event`.
- **Toets:** `licentie/toets.mjs:9-65` (puur), `licentie/toets.mjs:115`, `licentie/toets.mjs:144`, `licentie/toets.mjs:153`.
- **Zekerheid:** `[gecontroleerd]`; `gmail.mjs` en `po/po.mjs` (`leesQuote`, `pdfTekst`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `licentieRonde`, `leesBericht`, `leesAgreement`, `leesResellerQuote` | `licentie/licentie.mjs:236`, `licentie/licentie.mjs:208`, `licentie/licentie.mjs:44`, `licentie/licentie.mjs:79` |
| `ZOEK`, `QUOTE_ZOEK`, `vasteAfzender`, `dkimPast` | `licentie/licentie.mjs:29`, `licentie/licentie.mjs:35`, `licentie/licentie.mjs:197`, `licentie/licentie.mjs:200` |
| `elke('licentie', …)` | `server.mjs:2374` |
