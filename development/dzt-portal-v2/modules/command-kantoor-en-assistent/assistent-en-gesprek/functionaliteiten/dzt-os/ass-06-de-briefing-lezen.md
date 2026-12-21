# ASS-06 De briefing lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de app van DZT OS haalt één blok op met wat er nu speelt: een vaste samenvatting, de lopende en de volgende afspraak, nieuwe zakelijke mail, signalen, taken en tegels met tellers en een pad in de webapp. Geen taalmodel: de samenvatting is vast opgebouwd.
- **Stand in v1:** aan; de lezers worden bij de start aangesloten (`server.mjs:1668-1669`). Zonder aangesloten lezers geeft de route de vaste demo-briefing (`assistent/api.mjs:110`, `assistent/briefing.mjs:151-172`). `[gecontroleerd]`.
- **Wie:** zoals ASS-02. Elke bron wordt gelezen met de rechten van het account uit de JWT (`server.mjs:1665`, `server.mjs:1668`). De agenda alleen voor de eigenaar (`server.mjs:1667`).
- **Schermen:** geen scherm in het portaal; de tegels wijzen naar `/#mail`, `/#vandaag`, `/#ketens`, `/#offertes`, `/#uren` en `/#opvolgen` (`assistent/briefing.mjs:137-143`).
- **Routes, functie of taak:** `GET /api/assistant/v1/briefing` (`assistent/api.mjs:102-111`); `maakBriefing` (`assistent/briefing.mjs:184-220`) en `stelSamen` (`assistent/briefing.mjs:93-148`). Gelezen bronnen in het proces: de agenda, de inbox van DZT Mail (`/api/v1/inbox`), `GET /api/open`, de todo-stand (`leesStand`), `GET /api/achtergrond`, `GET /api/opvolgen`, `GET /api/ketens` en `GET /api/offertes` (`assistent/briefing.mjs:204-209`, `server.mjs:1668-1669`).
- **Regels:**
  - Hooguit 60 aanvragen per minuut per gebruiker, apart van de agenda (`assistent/api.mjs:20`, `assistent/api.mjs:102-105`).
  - Elke bron heeft een eigen tijdslimiet van 8 s; het resultaat wordt 20 s per gebruiker onthouden; gelijktijdige aanvragen delen één lezing; boven 50 gebruikers wordt het geheugen leeggemaakt (`assistent/briefing.mjs:184-198`, `assistent/briefing.mjs:216`).
  - Valt een bron uit, dan een signaal `<bron> niet bereikbaar` en de rest gewoon (`assistent/briefing.mjs:96`). Vallen alle bronnen uit of is er geen account, dan `mode: 'leeg'`, nooit de demo (`assistent/briefing.mjs:202`, `assistent/briefing.mjs:213-215`).
  - Afspraken: niet afgezegd, niet door de gebruiker afgewezen, geen werklocatie of afwezigheid, voor `now_event` en `next_event` geen hele dag en geen titel die met reis begint; `next_event` vandaag of morgen (`assistent/briefing.mjs:26-28`, `assistent/briefing.mjs:40-47`). Van een afspraak alleen titel, tijden, plek of "online" en het aantal deelnemers (`assistent/briefing.mjs:31-37`).
  - Mail: ongelezen, geen spam, niet privé, laatste 24 uur, hooguit 5, alleen afzender, onderwerp en tijd; `needs_action` als de bak `todo`, `urgent` of `gevraagd` is (`assistent/briefing.mjs:60-69`, `assistent/briefing.mjs:14`).
  - Taken: hooguit 15, gesorteerd op te laat, vandaag, open (`assistent/briefing.mjs:71-78`).
  - Signalen uit rode rondes, een Gmail-koppeling die niet werkt, mail die actie vraagt, klanten die wachten, stille tickets, uren te bevestigen, deals die 5 dagen of langer stil liggen (10 of meer is urgent), te late taken en de volgende afspraak van vandaag; hooguit 10, eerst op niveau en dan op tijd (`assistent/briefing.mjs:101-126`, `assistent/briefing.mjs:83`). Rijen met zaaksoort `prive` of `reis` tellen niet (`assistent/briefing.mjs:16`, `assistent/briefing.mjs:80-81`).
  - Zeven tegels in vaste volgorde, hooguit 9; de tegel NERYX staat altijd op "niet gekoppeld" en `alarm` is altijd `null`; `goals` is leeg (`assistent/briefing.mjs:136-147`).
  - De begroeting: de voornaam uit `gebruiker.naam`, anders uit het e-mailadres (`assistent/briefing.mjs:175-178`).
  - Fit, Groei en Verbouwing worden niet gelezen (`assistent/briefing.mjs:8`).
- **Gegevens:** leest via de genoemde routes; zelf geen tabel.
- **Toets:** `assistent/toets-briefing.mjs:13` tot `assistent/toets-briefing.mjs:136` (afspraken, mail, taken, signalen, `stelSamen`, `maakBriefing`, de route).
- **Zekerheid:** `[gecontroleerd]` voor de samenstelling; wat de bronroutes zelf filteren is beschreven bij hun eigen modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakBriefing`, `stelSamen`, `samenvatting` | `assistent/briefing.mjs:184`, `assistent/briefing.mjs:93`, `assistent/briefing.mjs:85` |
| `nuEnVolgende`, `nieuweMail`, `takenVan` | `assistent/briefing.mjs:40`, `assistent/briefing.mjs:63`, `assistent/briefing.mjs:73` |
| Aansluiten van de lezers | `server.mjs:1665-1669` |
