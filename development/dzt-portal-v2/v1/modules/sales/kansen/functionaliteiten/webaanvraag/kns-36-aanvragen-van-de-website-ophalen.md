# KNS-36 Aanvragen van de website ophalen

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vijf minuten haalt de server nieuwe aanvragen van het formulier op neryx.io uit Cloudflare KV, keurt ze opnieuw en zet ze in `web_aanvraag`, met een belletje voor de eigenaar. Er komt geen klant of kans vanzelf.
- **Stand in v1:** aan als achtergrondtaak, soort regel (`server.mjs:2213-2218`, `achtergrond.mjs:41`); zonder het geheim `cloudflare-kv` geeft de ronde `geen_token` en doet niets (`webaanvraag/aanvraag.mjs:59`, `server.mjs:2215`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; het belletje gaat naar het account met het adres van de eigenaar (`server.mjs:2214`).
- **Schermen:** geen scherm voor de ronde; het belletje opent `#vandaag` in de app sales (`webaanvraag/aanvraag.mjs:93-94`); de aanvragen staan in DZT Sales › Vandaag (KNS-37).
- **Routes, functie of taak:** taak `webaanvraag`, `elke('webaanvraag', 5 * 60e3, …)` (`server.mjs:2213`); `webRonde` (`webaanvraag/aanvraag.mjs:58-97`); `keurAanvraag` (`webaanvraag/aanvraag.mjs:24-37`); `cf` (`webaanvraag/aanvraag.mjs:40-47`).
- **Regels:** het Cloudflare-account staat als vaste waarde in de code (`webaanvraag/aanvraag.mjs:16`, waarde niet overgenomen); de namespace wordt op naam gezocht, hooguit 20 pagina's (`webaanvraag/aanvraag.mjs:60-67`). Sleutels met het voorvoegsel `aanvraag:`, tot 10.000 (`webaanvraag/aanvraag.mjs:68-74`). Bekende sleutels (in `web_aanvraag` of `web_aanvraag_afgekeurd`) worden overgeslagen (`webaanvraag/aanvraag.mjs:75-77`). Per ronde hooguit `PER_RONDE` = 25 nieuwe, oudste eerst; de rest volgt in de volgende ronde (`webaanvraag/aanvraag.mjs:50`, `webaanvraag/aanvraag.mjs:77-79`, `webaanvraag/aanvraag.mjs:95`). Een sleutel die niet te lezen is, probeert de volgende ronde opnieuw (`webaanvraag/aanvraag.mjs:80-83`). De keuring: naam, organisatie, een geldig e-mailadres en een datum zijn nodig; teksten worden ingekort; pakket uit een vaste lijst, anders `weet-niet` (`webaanvraag/aanvraag.mjs:24-37`). Een afgekeurde sleutel gaat naar `web_aanvraag_afgekeurd` (`webaanvraag/aanvraag.mjs:85`); de opruimronde wist die na 100 dagen (`achtergrond.mjs:274`). Eén belletje per ronde: bij één aanvraag met organisatie en naam, bij meer het aantal (`webaanvraag/aanvraag.mjs:93-94`). Elk verzoek naar Cloudflare heeft een time-out van 20 seconden; een fout wordt een code (`webaanvraag/aanvraag.mjs:40-46`). In het log alleen tellingen (`server.mjs:2216`).
- **Gegevens:** schrijft `web_aanvraag`, `web_aanvraag_afgekeurd`, `inbox` (via `inbox_meld`); leest `gebruiker`. Extern: `api.cloudflare.com`, alleen lezen.
- **Toets:** `webaanvraag/toets.mjs:12` (keuring), `webaanvraag/toets.mjs:23` (ronde), `webaanvraag/toets.mjs:56` (belletje), `webaanvraag/toets.mjs:61` (tweede ronde), `webaanvraag/toets.mjs:93` (de rem van 25).
- **Zekerheid:** `[gecontroleerd]`. Of het token in productie staat is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `webRonde`, `keurAanvraag`, `cf`, `PER_RONDE`, `PAKKETTEN` | `webaanvraag/aanvraag.mjs:58`, `webaanvraag/aanvraag.mjs:24`, `webaanvraag/aanvraag.mjs:40`, `webaanvraag/aanvraag.mjs:50`, `webaanvraag/aanvraag.mjs:18` |
| De taak | `server.mjs:2213` |
