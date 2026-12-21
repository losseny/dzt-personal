# MLW-04 Vergeten mail wegen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** staat er geen nieuwe mail klaar, dan weegt de ronde een ouder gesprek van een bekende relatie waarin het laatste bericht inkomend is en waarop niemand antwoordde.
- **Stand in v1:** aan binnen de weegronde (achter `mail.weging`, MLW-01); geen eigen flag (`mail/weging.mjs:365-382`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; onderdeel van de weegronde.
- **Schermen:** geen eigen scherm; de weging krijgt `vergeten = true` (`mail/weging.mjs:482`).
- **Routes, functie of taak:** `weegRonde` (`mail/weging.mjs:365-382`).
- **Regels:** alleen als de gewone query niets gaf en er meer dan `RESERVE` (30) aanroepen over zijn (`mail/weging.mjs:366`); hooguit `VERGETEN_MAX` (10) per dag (`mail/weging.mjs:63`, `mail/weging.mjs:367-368`); de poort noemde het een bekende relatie of een gesprek waarin hij zelf schreef (`mail/weging.mjs:371`); het laatste inkomende bericht is ouder dan drie dagen en jonger dan `VERGETEN_DAGEN` (14), of het gesprek hangt aan een keten (`mail/weging.mjs:372-373`); daarna niets uitgaands (`mail/weging.mjs:374-375`); niet op Klaar en niet door hem op info of spam gezet (`mail/weging.mjs:376`); niet alleen in Cc (`mail/weging.mjs:377-378`). Urgent geldt niet bij vergeten mail (`mail/weging.mjs:482`, `mail/weging.mjs:519`). Het afzendergeheugen slaat vergeten mail over (`mail/weging.mjs:431`).
- **Gegevens:** zoals MLW-01; telt `mail_weging_dag.vergeten` (`mail/weging.mjs:521`).
- **Toets:** `mail/toets.mjs:2247` (Fase 5: vergeten mail wegen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak vergeten in `weegRonde`, `VERGETEN_MAX`, `VERGETEN_DAGEN` | `mail/weging.mjs:365`, `mail/weging.mjs:63` |
