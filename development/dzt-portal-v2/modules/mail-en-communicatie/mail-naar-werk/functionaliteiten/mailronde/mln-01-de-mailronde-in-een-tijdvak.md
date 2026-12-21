# MLN-01 De mailronde in een tijdvak

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op werkdagen om 08:00 en 13:00 bekijkt het systeem de nieuwe zakelijke mail en zet wat DZT moet doen als projecttaak in een project. Elk tijdvak draait hooguit één keer. De ronde legt alleen ids, codes en tellingen vast.
- **Stand in v1:** schaduw: de flag `mail.ronde` begint uit en `mail.ronde.schaduw` begint aan (`migraties/1405-mail-ronde.sql:15-18`). In de schaduw kiest de ronde wel taken maar schrijft ze niet (`mail/mailronde.mjs:223`). Met beide uit doet de ronde niets (`mail/mailronde.mjs:31`, `mail/mailronde.mjs:181`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; een achtergrondtaak. De audit van een geschreven taak heeft geen actor (`mail/mailronde.mjs:168`).
- **Schermen:** geen scherm voor de ronde zelf; wat hij schreef staat onder Uit mail (MLN-05).
- **Routes, functie of taak:** de taak `mail-ronde` met interval `5 * 60e3` (`server.mjs:1867-1872`); functie `mailRonde` (`mail/mailronde.mjs:179-232`); `tijdvak` (`mail/mailronde.mjs:34-38`); `stand` (`mail/mailronde.mjs:31`).
- **Regels:**
  - Het tijdvak is de datum plus het uur, alleen als het in Amsterdam een werkdag is en het uur 8 of 13 is (`mail/mailronde.mjs:23`, `mail/mailronde.mjs:34-38`). Of het een werkdag is, bepaalt `isWerkdag` uit `urenapp/herinnering.mjs` (`mail/mailronde.mjs:21`).
  - Buiten een tijdvak: status `buiten` (`mail/mailronde.mjs:182-183`). Eén rij per tijdvak in `mail_ronde_log`; staat die er al, dan `al_gedaan` (`mail/mailronde.mjs:185`, `migraties/1405-mail-ronde.sql:6`).
  - Het venster: sinds het begin van de vorige ronde, hooguit drie dagen terug; zonder vorige ronde één dag (`mail/mailronde.mjs:184`, `mail/mailronde.mjs:191-192`).
  - Hooguit 30 gesprekken gaan naar het model, in blokken van 6 per aanroep (`mail/mailronde.mjs:23`, `mail/mailronde.mjs:201`, `mail/mailronde.mjs:204`). Hooguit 15 taken per ronde (`mail/mailronde.mjs:23`, `mail/mailronde.mjs:218`).
  - Het model is `sonnet` via `vraagClaudeCli` met een time-out van vijf minuten (`mail/mailronde.mjs:179`). Bij een fout van het model telt het blok als `fout` en wordt de status `model_fout`, of `ai_uit` als de AI uit staat; de ronde gaat door met het volgende blok (`mail/mailronde.mjs:213`).
  - Aan het eind komen einde, status, tellingen en de lijst van gekozen taken (alleen ids en codes) in `mail_ronde_log` (`mail/mailronde.mjs:225`, `mail/mailronde.mjs:230`).
  - De taak geeft alleen `ok`, `uit`, `buiten` en `al_gedaan` als goed terug; elke andere status meldt hij als fout met de code (`server.mjs:1870-1871`). `mail-ronde` staat in `CLAIMT_PERIODE`: met de AI uit wordt de tik een pauze (`achtergrond.mjs:60`, `achtergrond.mjs:148`).
- **Gegevens:** schrijft `mail_ronde_log`, `projectstap`, `project.row_version`, `audit_event`; leest `feature_flag`, `mail_threads`, `mail_messages`, `mailboxes`, `mail_weging`, `todo`, `werk_mail`, `werkitem`, `mail_thread_projects`, `mail_koppelregel`, `project`, `gebruiker`.
- **Toets:** `mail/toets-mailronde.mjs:18-30` (begint in de schaduw, tijdvak), `mail/toets-mailronde.mjs:108-121` (buiten het tijdvak, één keer per tijdvak).
- **Zekerheid:** `[gecontroleerd]`. Of de flags in productie aan staan is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mailRonde`, `tijdvak`, `stand` | `mail/mailronde.mjs:179`, `mail/mailronde.mjs:34`, `mail/mailronde.mjs:31` |
| De taak `mail-ronde` | `server.mjs:1867` |
