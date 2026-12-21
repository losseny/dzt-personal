# KTH-24 De check-in van de week

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een teamlid vult één keer per week in hoe blij hij is (1 tot 10), of hij zijn werk goed kon doen met de reden, of hij een gesprek wil, eens per maand iets over Learning en tools; eventueel één klein verbeterpunt. Opnieuw invullen past de check-in van die week aan. De check-in gaat nooit naar een model.
- **Stand in v1:** aan (`kantoor/feedback.mjs:202-236`). `[gecontroleerd]`.
- **Wie:** iedereen behalve de agent kan de route aanroepen (`kantoor/feedback.mjs:195`); het scherm biedt hem alleen aan een teamlid (`dzt-schil.js:764`, `dzt-schil.js:792`, `kantoor/feedback.mjs:182`).
- **Schermen:** de check-in in de schil van het portaal (`checkin`, `dzt-schil.js:789` en verder; de knop in het feedbackvenster op `dzt-schil.js:765`), module schil-en-home. Command verwijst naar het portaal (`app.js:1433-1434`).
- **Routes, functie of taak:** `POST /api/feedback` met `soort: 'week'` (`kantoor/feedback.mjs:202-236`).
- **Regels:**
  - `cijfer` een geheel getal van 1 tot 10; `gesprek` ja of nee; `werk` leeg of ja, deels of nee (`kantoor/feedback.mjs:203-205`).
  - `verbeter` leeg of een object met `waar` (kantoor, portaal, tools, learning of anders) en een tekst van hooguit 300 tekens (`WAAR`, `kantoor/feedback.mjs:49`, `kantoor/feedback.mjs:206`, `kantoor/feedback.mjs:208`).
  - `goed`, `minder`, `werk_reden`, `learning` en `tools` hooguit 2000 tekens (`kantoor/feedback.mjs:207-208`).
  - De week is `checkinWeek` van nu (`kantoor/feedback.mjs:208`). De route kijkt niet of de check-in openstaat; dat doet alleen het scherm (`dzt-schil.js:792`).
  - Eén rij per persoon per week (unieke index, `migraties/1062-feedback.sql:34`); opnieuw invullen werkt cijfer en gesprek bij en laat velden die niet zijn meegestuurd zoals ze waren (`kantoor/feedback.mjs:209-218`).
  - "Ik wil een gesprek" geeft een belletje aan de eigenaar (KTH-22, `kantoor/feedback.mjs:219`).
  - Het verbeterpunt wordt één gewone melding met als scherm "check-in <waar>"; aanpassen maakt geen tweede (`verbeter_id`, `kantoor/feedback.mjs:220-227`). Die melding wordt daarna ingedeeld (`kantoor/feedback.mjs:231-234`).
  - Een ingevulde check-in telt voor vijf punten in het seizoen, één per persoon per week (`migraties/1223-checkin.sql:6-7`, `migraties/1223-checkin.sql:61`, module team-en-leren).
- **Gegevens:** schrijft `feedback` (soort `week`; eventueel ook een melding).
- **Toets:** `kantoor/toets-feedback.mjs:63-71`, `kantoor/toets-feedback.mjs:184-222`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `soort === 'week'` | `kantoor/feedback.mjs:202` |
| `checkin` in de schil | `dzt-schil.js:789` |
| `seizoen_punt`, check-in | `migraties/1223-checkin.sql:61` |
