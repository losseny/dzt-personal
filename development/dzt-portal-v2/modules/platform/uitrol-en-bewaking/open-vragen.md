# Uitrol en bewaking: open vragen en niet onderzocht

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Draait de voordeur van fase 2 in productie, of loopt het klantportaal nog door de tunnel (`voordeur/LEESMIJ.md:24`)?
- Is de Drive-kopie ingericht (wachtwoordzin en aanmelding) en staat de zin ook op de tweede plek die het commentaar noemt (`backup.mjs:73-74`)?
- Draait de workflow `portaal-bereikbaar` op GitHub en wie krijgt de mail bij een fout?
- Wie mag in productie een migratie terugdraaien? `CLAUDE.md:109` noemt het "het besluit van een mens".
- Wanneer hoort `bijwerken` in plaats van `uitrollen` (`docs/handboek/uitrollen.md:195`)?
- Wordt de herstelproef op een vast moment gedraaid? In de code is er geen taak voor.
- Staan de schakelaars van de wachter (mail, sluiten) aan? `CLAUDE.md:3395` zegt "Beide staan aan" `[alleen documentatie]`.
- Hoe is bepaald welke rol echt terugzetten doet (`docs/handboek/storingsdraaiboek.md:238`)?

Buiten de code (de stand in productie):

- Of de taken `DZT Uren`, `DZT Uren Wachter`, `Ketting Tunnel` en "GitHub Push" geregistreerd zijn en met welke instellingen.
- De inhoud van `config.json`, `backup/laatste.json`, `logs/laatste-goed.txt`, `logs/wachter-stand.json` en de logs.
- De plannen waar de code naar verwijst (`plannen/verbeterpunten-20dec.md`, `plannen/portaal-claude-codex-15dec.md`) staan niet in de repo.
- De configuratie van de tunnel (`cloudflared`) en van Cloudflare Access.

Niet onderzocht in de code:

- `drive.mjs` (alleen de namen van de functies), `geheimen.mjs`, `klantportaal/smtp.mjs`, `mail/gmail/crypto.mjs`, `toetsdb.mjs`.
- `db.mjs` buiten `openDb`, `terugMigratie` en de kop van `migreer`.
- `scripts/proef.mjs` vanaf regel 387 (de functies per onderdeel) en regels 176-287 (alleen op `PROEF_` doorzocht).
- De scripts in `scripts/` van andere modules, behalve `scripts/kantoor.mjs` en `scripts/eigenaar-slot.mjs`.
- `kantoor/feedback-werk.mjs` (de vierde herstartweg), `codex/publicatie.mjs` (`inVenster`: het uitrolvenster voor Codex).
- De sloten per host in `server.mjs` voor `/api/health`.
- De toetsbestanden regel voor regel.
- `docs/handboek/storingsdraaiboek.md` is alleen op koppen en trefwoorden gelezen.
