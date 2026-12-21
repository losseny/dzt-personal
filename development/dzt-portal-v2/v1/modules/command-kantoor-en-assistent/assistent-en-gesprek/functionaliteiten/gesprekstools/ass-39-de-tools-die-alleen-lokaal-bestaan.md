# ASS-39 De tools die alleen lokaal bestaan (privé, HR en chat)

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de lokale koppeling van de eigenaar staan ook tools voor Groei en Leren, Financiën, Strategie, HR en de teamchat. Van deze onderdelen beschrijft dit document alleen wat de tools kunnen en wie erbij mag, niet de inhoud.
- **Stand in v1:** alleen lokaal: `mcp.mjs` zet `groei`, `financien`, `strategie`, `hr` en `chat` aan (`mcp.mjs:274`); `mcp-http.mjs` niet (`mcp-http.mjs:60`). De server houdt de routes voor het agent-account dicht (`server.mjs:392`). `[gecontroleerd]`.
- **Wie:** de eigenaar (lokaal).
- **Schermen:** geen scherm; de tools noemen het blok of de link om het te tonen (`mcp-tools.mjs:472`, `mcp-tools.mjs:533`, `mcp-tools.mjs:553`, `mcp-tools.mjs:607`, `mcp-tools.mjs:664`).
- **Routes, functie of taak:**
  - Groei en Leren: `groei_lezen`, `groei_vinken`, `groei_stap_klaar`, `groei_punt_toevoegen`, `leren_stuk_lezen` (`mcp-tools.mjs:48`, `mcp-tools.mjs:466-535`): lezen, een punt afvinken, een stap klaar of heropen, een punt erbij; geen tool om een stap te verwijderen (`mcp-tools.mjs:439`).
  - Financiën: `financien_lezen`, `begroting_zet` (`mcp-tools.mjs:50`, `mcp-tools.mjs:542-564`): lezen en één regel van de begroting zetten of weghalen.
  - Strategie: `strategie_lezen`, `strategie_vastleggen` (`mcp-tools.mjs:52`, `mcp-tools.mjs:571-609`): lezen en een vraag of besluit vastleggen.
  - HR: `hr_lezen`, `hr_schrijven` (`mcp-tools.mjs:54`, `mcp-tools.mjs:652-708`): lezen en schrijven; een item kan weggehaald worden (`weg`, `mcp-tools.mjs:689`).
  - Chat: `chat_groepen`, `chat_lezen` (`mcp-tools.mjs:56`, `mcp-tools.mjs:617-639`): alleen lezen, alleen groepen die een lid koppelbaar maakte; hooguit 200 berichten per aanroep (`mcp-tools.mjs:633`).
- **Regels:**
  - Een stap of punt wordt op id of een uniek stuk tekst gevonden, nooit geraden (`vindStap`, `vindPunt`, `mcp-tools.mjs:446-464`).
  - Wijzigen van een strategievraag, HR-map of HR-item vraagt `row_version` (`mcp-tools.mjs:604`, `mcp-tools.mjs:694`).
  - `hr_schrijven` weigert tekst met een IBAN of een BSN van negen cijfers die de elfproef haalt (`mcp-tools.mjs:648-650`, `mcp-tools.mjs:693`).
  - Een nieuwe strategievraag of nieuw HR-item krijgt een `opdracht_id` zodat herhalen geen tweede maakt (`mcp-tools.mjs:605`, `mcp-tools.mjs:701`).
- **Gegevens:** via de routes van de privémodules, HR en chat; inhoud niet beschreven.
- **Toets:** geen toets gevonden in de bestanden van deze module die deze tools aanroept; `scherm/toets.mjs:318` toetst dat het agent-account `/api/groei` en `/api/chatkoppeling` niet bereikt.
- **Zekerheid:** `[gecontroleerd]` voor registratie en grenzen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `registreerGroei`, `registreerFinancien`, `registreerStrategie`, `registreerChat`, `registreerHr` | `mcp-tools.mjs:466`, `mcp-tools.mjs:542`, `mcp-tools.mjs:571`, `mcp-tools.mjs:617`, `mcp-tools.mjs:652` |
| `heeftPersoonsnummer` | `mcp-tools.mjs:650` |
