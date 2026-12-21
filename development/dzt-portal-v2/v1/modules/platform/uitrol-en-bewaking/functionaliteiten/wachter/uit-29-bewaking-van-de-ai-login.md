# UIT-29 Bewaking van de AI-login

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk halfuur vraagt de wachter aan de Claude-CLI op de server of die is ingelogd. Is hij uitgelogd, dan gaat er één mail; is hij daarna weer ingelogd, dan nog één.
- **Stand in v1:** aan, onder de schakelaar van de mail (UIT-31).
- **Wie:** dezelfde vaste ontvanger als UIT-27.
- **Schermen:** geen scherm; een mail; `node wachter.mjs stand` toont de AI-login (`wachter.mjs:459`).
- **Routes, functie of taak:** geen route; `aiIngelogd` (`wachter.mjs:328-336`), `aiVolgende` (`wachter.mjs:120-130`), het blok in `ronde` (`wachter.mjs:415-423`).
- **Regels:**
  - De controle loopt als de vorige minstens 30 minuten geleden was (`wachter.mjs:416`).
  - Het commando is `claude auth status`; alleen het veld `loggedIn` wordt gelezen; tijdslimiet 30.000 ms. Het programma komt uit `CLAUDE_BIN`, anders uit een vast pad in het profiel, anders `claude` (`wachter.mjs:331-335`).
  - Onbekend (de CLI ontbreekt of geeft geen JSON) verandert niets (`wachter.mjs:122`).
  - Uitgelogd: één mail zodra mailen mag; de eerste keer ook `ai_uitgelogd` in het log (`wachter.mjs:123-126`, `wachter.mjs:421`).
  - Weer ingelogd: een mail alleen als de eerste verstuurd was (`wachter.mjs:128-129`).
  - Dezelfde grenzen als UIT-27: stille uren en 4 mails per dag samen (`wachter.mjs:418`).
  - De mail noemt het commando `claude auth login` (`wachter.mjs:209`).
- **Gegevens:** geen tabellen; `logs/wachter-stand.json` (`ai`).
- **Toets:** `wachter-toets.mjs:72`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `aiIngelogd`, `aiVolgende` | `wachter.mjs:328`, `wachter.mjs:120` |
| Het blok in `ronde` | `wachter.mjs:415-423` |
