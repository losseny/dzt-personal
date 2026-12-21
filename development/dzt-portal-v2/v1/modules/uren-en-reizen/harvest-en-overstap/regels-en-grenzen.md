# Harvest en overstap: regels en grenzen

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Harvest alleen lezen.** De import schrijft nooit naar Harvest (`harvest.mjs:4`, `harvest.mjs:19`, `harvest.mjs:173`). De client kan wel schrijven met `body`; volgens het commentaar doet alleen de PO-regel dat (`harvest.mjs:19`).
- **Het portaal is de bron voor klanten en projecten.** Een bestaande klant of een bestaand project houdt naam, adres, klant, code, facturatie en stand; alleen `harvest` wordt bijgewerkt (`harvest.mjs:81-83`, `harvest.mjs:97-99`). Taken en taken per project worden wel overschreven (`harvest.mjs:89-90`, `harvest.mjs:106-107`).
- **Rol alleen de eerste keer.** Een bestaand account houdt zijn rol (`harvest.mjs:71-74`).
- **Een vaste week verandert niet.** Uren in een ingediende of goedgekeurde week slaat de import over (`harvest.mjs:128-134`).
- **Tarieven niet over eigen tarieven heen.** Alleen voor een project zonder verkooptarief (`harvest.mjs:111`, `harvest.mjs:122`).
- **Vergrendelde uren.** De trigger `uur_slot` weigert wijzigen en wissen van een vergrendeld uur, behalve met `app.import` aan en niet als de runtime-rol `dzt_uren` (`migraties/007-rechten-runtime-rol.sql:19-26`). De import zet `app.import` in zijn transactie (`harvest.mjs:69`) en draait als eigenaar (`harvest.mjs:199`). `vergrendeld` gaat in de import nooit terug naar onwaar (`harvest.mjs:141`).
- **Idempotent.** Opnieuw draaien werkt bij op `harvest_id`, gebruikers op e-mail (`harvest.mjs:3`, `harvest.mjs:73`, `harvest.mjs:83`, `harvest.mjs:138`, `harvest.mjs:182`). Een ongewijzigd uur krijgt geen nieuwe `row_version` (`harvest.mjs:142-144`).
- **Alles of niets voor de import, niet voor de facturen.** Stamdata, tarieven en uren in één transactie (`harvest.mjs:66-68`, `harvest.mjs:152-156`); de facturen elk apart (`harvest.mjs:178-187`).
- **Wat in Harvest gewist wordt, blijft hier staan.** Voor uren en stamdata (`harvest.mjs:11`) en voor facturen (`harvest.mjs:175`). De runtime heeft geen DELETE op `harvest_factuur` (`migraties/1317-harvest-facturen.sql:27-29`).
- **Geen dubbele facturen.** Het archief laat een nummer weg dat als uitgegeven factuur in het portaal staat (`harvest.mjs:212-216`).
- **De betaalstand van het portaal gaat voor.** `portaal_betaald_op` wint van de Harvest-status bij het lezen (`harvest.mjs:214`, `harvest.mjs:218`); de import overschrijft die kolommen niet (`harvest.mjs:180`, `migraties/1375-harvest-betaald-portaal.sql:2-3`).
- **De overstapcheck leest alleen** (`overstap.mjs:2`).
- **Audit.** `harvest.import` per import zonder actor, met de telling en `van` (`harvest.mjs:151`); `migratie.rollen` bij 008 (`migraties/008-rollen-uit-harvest.sql:11-12`). De ronde en het archief schrijven geen audit; de ronde logt alleen tellingen (`server.mjs:1988`).
- **Log zonder inhoud.** Het afkoppelscript logt alleen tellingen en codes (`scripts/harvest-afkoppelen.mjs:10`).
