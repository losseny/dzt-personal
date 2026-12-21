# Chat en teambord: toetsen

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `chat/toets.mjs` | ja (`package.json:18`); los met `npm run toets:chat` (`package.json:69`) | C2 alleen actieve accounts van DZT (`chat/toets.mjs:34`); hetzelfde gesprek van beide kanten (`:41`); de inbox zonder tekst (`:47`); lezen, verversen en gelezen (`:54`); gelezen per lid (`:62`); dezelfde inbox-regel weer ongelezen (`:65`); C3 geen lid, geen toegang (`:69`); @naam (`:79`); foute invoer (`:93`); scherm delen: schakelaar, vast bericht, signalen, gestart, stoppen, verlopen, logboek en audit (`:98-147`); koppelbare groepen (`:148-267`); draadjes, reacties en typen (`:270-303`); C5 een jaar bewaren (`:306`); C4 vertrokken collega (`:312`); de audit zonder tekst (`:316`); migratie 1207 heen, terug en heen (`:318`) |
| `teambord/toets.mjs` | ja (`package.json:18`); los met `npm run toets:teambord` (`package.json:111`) | De tegel puur: beschikbaar, focus uit de agenda, zelf wint, bezig met, stagiair, afspraak zonder titel, vrij is Afwezig, buiten werktijd (`teambord/toets.mjs:7-38`); K7 (`:67`); het team zonder partner (`:76`); de modus (`:85`); focus en Dringend in de chat (`:93`, `:101`, `:109`); ongelezen op de tegel (`:112`); de ronde (`:115-125`); Morning sync (`:126`) |
| `werk/toets-partner.mjs` | ja (`package.json:18`) | De partner krijgt geen chat en staat niet in de lijst van collega's (`werk/toets-partner.mjs:16`, `werk/toets-partner.mjs:183`, `werk/toets-partner.mjs:193-196`) |
| `werk/toets-offline.mjs` | ja (`package.json:18`) | `/api/chat` wordt niet bewaard voor offline (`werk/toets-offline.mjs:28`) |
| `kantoorscherm/toets.mjs` | ja (`package.json:18`) | Het kantoorscherm krijgt geen `/api/chat` en staat niet in de lijst van collega's (`kantoorscherm/toets.mjs:205`, `kantoorscherm/toets.mjs:215`) |
| `klantportaal/toets.mjs`, `marketing/toets.mjs` | ja (`package.json:18`) | `GET /api/chat` staat in de lijst van paden die deze rollen niet krijgen (`klantportaal/toets.mjs:95`, `marketing/toets.mjs:53`) |
| `scherm/toets.mjs` | ja (`package.json:18`) | `GET /api/chatkoppeling` en `GET /api/chatkoppeling/3` staan in de lijst voor het agent-slot (`scherm/toets.mjs:318-320`) |

`bouwpoort.json:83` noemt `teambord/toets.mjs` met het getal 12 onder `datums`; wat dat getal betekent, is niet onderzocht `[onbekend]`.
`chat/toets.mjs` staat niet in `bouwpoort.json`.

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels: de schermen in een browser (`werk/scherm.js` chat en scherm
delen, `portaal/portaal.js` team, `dzt-schil.js` teller en icoon), de echte WebRTC-verbinding, het script `teambord/schakelaar.mjs`,
het opruimen bij meer dan één serverproces en de leesroute van Claude met het privacyfilter aan of kapot (`[onbekend]`: het blok
`chat/toets.mjs:148-267` is niet regel voor regel gelezen). De toetsbestanden zijn niet regel voor regel gelezen; wat een blok precies
beweert, is `[onbekend]`.
