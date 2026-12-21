# VSL-02 Wispr-meetings als klantnotitie

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk kwartier leest het portaal de afgeronde meetings van de eigenaar in Wispr Flow en zet elke nieuwe als notitie neer, met de samenvatting en zijn eigen notities. Daarna pakken het klantdossier en de Notion-kopie de notitie op zoals elke notitie; deze ronde maakt zelf geen concept of taak (`wispr/lezer.mjs:6-8`).
- **Stand in v1:** flag `wispr`, beginwaarde true (`migraties/1050-wispr.sql:11-13`, `wispr/lezer.mjs:114`). Zonder koppeling doet de ronde niets (`wispr/lezer.mjs:115`). `[gecontroleerd]`.
- **Wie:** de eigenaar: de taak zoekt de gebruiker met het e-mailadres `EIGENAAR` en stopt zonder hem (`server.mjs:2276-2277`); de notitie komt op zijn naam (`wispr/lezer.mjs:139-141`).
- **Schermen:** geen eigen scherm. De notitie staat in Notities (`app.js:534`); in de projectmeetings is te zien dat een notitie uit Wispr komt (`werk/projectnotitie.mjs:176-177`, module `projecten`).
- **Routes, functie of taak:** achtergrondtaak `wispr`, elke `15 * 60e3` ms (`server.mjs:2275`), soort regel (`achtergrond.mjs:46`); functie `wisprRonde` (`wispr/lezer.mjs:113-161`); MCP-tools van Wispr `search_meetings` en `get_meeting` (`wispr/lezer.mjs:121`, `wispr/lezer.mjs:129`).
- **Regels:**
  - Gezocht wordt vanaf het laatste van twee momenten: `sinds` (de eerste koppeling) of drie dagen terug (`TERUG_DAGEN`), met hooguit 50 meetings per vraag (`wispr/lezer.mjs:29`, `wispr/lezer.mjs:116-117`, `wispr/lezer.mjs:121`).
  - Overgeslagen: niet afgerond, gedeeld (in de lijst of bij het ophalen) en al bekend in `wispr_meeting` (`wispr/lezer.mjs:122-124`, `wispr/lezer.mjs:130`).
  - Een titel die de privéregel van de agenda raakt (`PRIVE` uit `uren.mjs:135`) wordt niet opgehaald; er komt een rij met stand `prive`, zodat hij niet terugkomt (`wispr/lezer.mjs:128`).
  - De notitietekst is de samenvatting plus "### Eigen notities" en een voetregel met het tijdstip; links naar `notes.wisprflow.ai` worden weggehaald; het transcript en de deellink worden nooit gelezen (`wispr/lezer.mjs:38-43`, `wispr/lezer.mjs:13`).
  - De titel is hooguit 200 tekens, leeg wordt "Meeting" (`wispr/lezer.mjs:127`).
  - Eén meeting geeft één notitie: de `uuid` komt vast uit het id van de meeting, met `ON CONFLICT (uuid) DO NOTHING` (`wispr/lezer.mjs:32-35`, `wispr/lezer.mjs:139-141`).
  - Notitie en rij in `wispr_meeting` (met `start` en `eind` voor het verslag) gaan in één transactie (`wispr/lezer.mjs:135-148`).
  - Een fout bij één meeting telt in `fout` en houdt de rest niet tegen; in het log alleen een code (`wispr/lezer.mjs:149-153`). Een verlopen login (`UnauthorizedError`) stopt de ronde met stand `opnieuw_koppelen` (`wispr/lezer.mjs:150`, `wispr/lezer.mjs:156-158`).
  - De taak geeft `uit` bij vlag uit of niet gekoppeld, `ok` of `mislukt` (`server.mjs:2284`); een fout gaat met code en een melding van hooguit 160 tekens in het log (`server.mjs:2279-2282`).
- **Gegevens:** schrijft `notitie`, `wispr_meeting`; leest `feature_flag`, `gebruiker`, `project` en eerdere notities via `projectUitTitel` (zie VSL-03).
- **Toets:** `wispr/toets.mjs:22-127` (de ronde, niets dubbel, verlopen login, een fout houdt de volgende niet tegen).
- **Zekerheid:** `[gecontroleerd]`. De vorm van de antwoorden van Wispr is alleen uit de toets bekend (`wispr/toets.mjs:1-3`) `[onbekend]` voor productie.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wisprRonde`, `wisprTekst`, `wisprUuid`, `met` | `wispr/lezer.mjs:113`, `wispr/lezer.mjs:38`, `wispr/lezer.mjs:32`, `wispr/lezer.mjs:94` |
| Taak `wispr` | `server.mjs:2275-2285` |
