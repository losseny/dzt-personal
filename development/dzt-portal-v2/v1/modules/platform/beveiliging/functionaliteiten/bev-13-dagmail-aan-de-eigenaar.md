# BEV-13 Dagmail aan de eigenaar

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar krijgt hooguit één mail per werkdag met de nieuwe treffers: per melding de titel, de uiterste datum en per klant of er een contract, een ticket of een mailvoorstel is.
- **Stand in v1:** schaduw: achter de flag `beveiliging.mail` (beginwaarde true, `migraties/1445-securitybot-melding.sql:29`) en alleen in de stand `aan` (`beveiliging/bot.mjs:229-231`).
- **Wie:** ontvanger is alleen het adres `EIGENAAR` uit de configuratie van de server (`server.mjs:2195`, `server.mjs:316`, `beveiliging/melding.mjs:80`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `dagmailRonde` (`beveiliging/melding.mjs:73-85`) vanuit `beveiligingRonde` (`beveiliging/bot.mjs:231`); `dagmailTekst` (`beveiliging/melding.mjs:58-70`); verzenden met `relayMail` van de module Werk (`werk/escalatie.mjs:102-108`).
- **Regels:**
  - Niet zonder eigenaar, niet met de vlag uit, niet op zaterdag of zondag, niet op een feestdag, niet voor 08:30 en niet vanaf 18:00 Nederlandse tijd: uitkomst `niet nu` (`beveiliging/melding.mjs:74-75`).
  - Staat er voor die dag al een rij in `beveiliging_dagmail`: uitkomst `al` (`beveiliging/melding.mjs:76`).
  - Alleen treffers met de stand `nieuw` of `ticket` waarvan `gemaild` leeg is; zonder zulke treffers geen mail en geen rij: uitkomst `niets` (`beveiliging/melding.mjs:77-78`).
  - Voor het versturen komt de rij van de dag erin met de stand `bezig` en het aantal treffers (`beveiliging/melding.mjs:79`).
  - Na het versturen krijgt de rij de uitkomst van `relayMail` als stand (`beveiliging/melding.mjs:80-81`). Een fout bij het versturen geeft `mislukt` (`beveiliging/melding.mjs:80`).
  - Bij elke uitkomst behalve `mislukt` krijgen de treffers `gemaild` (`beveiliging/melding.mjs:82`).
  - De uiterste datum in de mail telt vanaf de dag van de mail (`beveiliging/melding.mjs:62`, `beveiliging/melding.mjs:80`).
  - Het onderwerp noemt het aantal treffers en het aantal klanten; de tekst sluit af met de link naar `#beveiliging` en de zin dat er niets naar klanten is gestuurd (`beveiliging/melding.mjs:66-68`).
  - De log krijgt alleen het aantal en de stand (`beveiliging/melding.mjs:83`).
- **Gegevens:** leest `advisory_treffer`, `advisory`, `klant`, `werkitem`, `feature_flag`; schrijft `beveiliging_dagmail` en `advisory_treffer.gemaild`.
- **Toets:** `beveiliging/toets.mjs:239` (alleen het adres van de eigenaar), `beveiliging/toets.mjs:262` (hooguit één per dag), `beveiliging/toets.mjs:270-271` (zaterdag en voor 08:30). De toets gebruikt een nepverzender die `verstuurd` teruggeeft (`beveiliging/toets.mjs:215`).
- **Zekerheid:** `[gecontroleerd]`; zie [knelpunten](../knelpunten.md) punt 1 over de uitkomst van de echte verzender. `feestdag` (`mail/planblok.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dagmailRonde`, `dagmailTekst`, `MAIL` | `beveiliging/melding.mjs:73`, `beveiliging/melding.mjs:58`, `beveiliging/melding.mjs:23` |
| `relayMail` (module Werk), `stuurViaRelay` (module Klantportaal) | `werk/escalatie.mjs:102`, `klantportaal/smtp.mjs:74` |
| De tabel `beveiliging_dagmail` | `migraties/1445-securitybot-melding.sql:12-17` |
