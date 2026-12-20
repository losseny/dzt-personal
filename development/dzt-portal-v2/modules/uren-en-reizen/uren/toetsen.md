# Uren: toetsen

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs` | ja (`package.json:18`) | 24 uur per dag (`toets.mjs:267`); de weekroute met rechten, dubbel indienen en gelijktijdig wijzigen (`toets.mjs:453`); de opmerking bij goedkeuren (`toets.mjs:485`); de eigen week van de eigenaar (`toets.mjs:497`); de correctie (`toets.mjs:518`); Harvest raakt geen regels van het portaal en geen vaste week (`toets.mjs:534`); tarieven en de snapshot (`toets.mjs:545`); de CSV (`toets.mjs:445`); de timer over middernacht en wintertijd (`toets.mjs:909`); agendasuggesties (`toets.mjs:933`); agenda overnemen (`toets.mjs:983`); koppelen en de automaat (`toets.mjs:1029`, `toets.mjs:1067`, `toets.mjs:1075`); de herkenning (`toets.mjs:1117`); de voorstellenroute (`toets.mjs:1198`); de assistent (`toets.mjs:1219`); de reisherkenning (`toets.mjs:1259-1396`); de import (`toets.mjs:2002`) |
| `toets-uren-reis-agenda.mjs` | ja, als invoer van `toets.mjs` (`toets.mjs:1262`) | Geen toets op zich: de agenda van 9 tot en met 11 november 2026 in de vorm van de bron |
| `urenapp/toets.mjs` | ja (`package.json:18`); los met `npm run toets:urenapp` (`package.json:158`) | De host (`urenapp/toets.mjs:45`); stuk met rit (`:108`); rapport en projectexport (`:118`, `:136`); Zoals gisteren (`:165`); voorstellen en tijdlijn (`:191`, `:196`); de rekenregels van `logica.js` (`:219-346`); Zeg het (`:349`); Ik ben bij en Klaar (`:358`); de herinnering (`:369`); weghalen (`:389`); de reisrij (`:398-583`); beurs (`:584`); offline (`:629-845`); Instellingen (`:846`); uren per taak (`:854`) |

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels: de schermen zelf in een browser (`app.js`, `urenapp/urenapp.js`), de wachtrij van Command voor uren, de trigger voor de inbox-melding, het script `scripts/uren.mjs`. De toetsbestanden zijn niet regel voor regel gelezen; wat een blok precies beweert is `[onbekend]`.
