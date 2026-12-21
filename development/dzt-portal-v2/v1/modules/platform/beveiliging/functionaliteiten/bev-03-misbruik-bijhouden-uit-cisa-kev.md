# BEV-03 Misbruik bijhouden uit CISA KEV

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem haalt de lijst van CISA met kwetsbaarheden die aantoonbaar misbruikt worden op en zet bij de bewaarde meldingen met zo'n nummer `misbruikt` op waar.
- **Stand in v1:** aan, achter de flag `beveiliging.bot` (beginwaarde true, `migraties/1435-securitybot.sql:72`); loopt ook in de stand `schaduw`.
- **Wie:** niemand; een achtergrondtaak.
- **Schermen:** geen scherm. Het gevolg is zichtbaar als het label "Wordt misbruikt" in de lijst (`werk/scherm.js:1416`).
- **Routes, functie of taak:** geen route; de taak `beveiliging` (`server.mjs:2194`); het deel KEV van `ophaalRonde` (`beveiliging/bot.mjs:47-54`); `leesKev` (`beveiliging/bronnen.mjs:107`).
- **Regels:**
  - Hooguit eens per 12 uur, gemeten aan de cursor van de bron `kev` (`beveiliging/bot.mjs:49`).
  - Adres: `KEV_URL` (`beveiliging/bronnen.mjs:11`).
  - Alleen geldige CVE-nummers tellen (`beveiliging/bronnen.mjs:12`, `beveiliging/bronnen.mjs:107`).
  - `misbruikt` gaat alleen van onwaar naar waar, nooit terug (`beveiliging/bot.mjs:52`, `beveiliging/bot.mjs:39`).
  - De cursor krijgt `catalogVersion` (`beveiliging/bot.mjs:53`).
  - KEV wordt als eerste van de drie bronnen gelezen; de lijst geldt voor de lezers van MSRC en CVE in dezelfde ronde (`beveiliging/bot.mjs:47`, `beveiliging/bot.mjs:60`, `beveiliging/bot.mjs:79`).
- **Gegevens:** leest en schrijft `beveiliging_cursor`; schrijft `advisory.misbruikt`.
- **Toets:** `beveiliging/toets.mjs:28-30`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ophaalRonde` (deel KEV) | `beveiliging/bot.mjs:47` |
| `leesKev`, `KEV_URL`, `CVE_RE` | `beveiliging/bronnen.mjs:107`, `beveiliging/bronnen.mjs:11`, `beveiliging/bronnen.mjs:12` |
