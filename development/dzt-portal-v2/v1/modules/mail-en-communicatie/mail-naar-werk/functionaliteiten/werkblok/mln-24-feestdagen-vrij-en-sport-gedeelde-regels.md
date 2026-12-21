# MLN-24 Feestdagen, vrij en sport: gedeelde regels

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `mail/planblok.mjs` levert de Nederlandse feestdagen, de werktijd en de patronen voor vrij en sport. Veel andere modules gebruiken ze.
- **Stand in v1:** aan, zonder flag. `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `feestdag` (`mail/planblok.mjs:70-73`), `pasen` (`mail/planblok.mjs:63-68`), `WERKDAG` (`mail/planblok.mjs:33`), `VRIJ` (`mail/planblok.mjs:58`), `SPORT` (`mail/planblok.mjs:56`), `GEEN_BLOK` (`mail/planblok.mjs:51`).
- **Regels:**
  - Feestdagen: nieuwjaar, tweede paasdag, koningsdag (26 april als 27 april op zondag valt), hemelvaart, tweede pinksterdag, beide kerstdagen; bevrijdingsdag alleen in een jaar deelbaar door vijf (`mail/planblok.mjs:69-73`). Goede vrijdag staat er niet in (`mail/planblok.mjs:72`).
  - `VRIJ` en `SPORT` zijn vaste woordpatronen; `SPORT` bevat ook een merknaam en een vaste titel (namen niet overgenomen, `mail/planblok.mjs:56`).
  - Gebruikt door onder andere `agenda.mjs:341`, `vandaag/moment.mjs:15`, `vandaag/open.mjs:17`, `locatie/kern.mjs:11`, `kantoorscherm/aanwezig.mjs:18`, `reiskosten.mjs:15`, `mail/stil.mjs:21`, `urenapp/herinnering.mjs:14`, `verlof/routes.mjs:20`, `offboarding/routes.mjs:16`, `werk/escalatie.mjs:24`, `hr/cijfers.mjs:12`, `beveiliging/melding.mjs:17`, `amex/fleurmail.mjs:18`.
- **Gegevens:** geen.
- **Toets:** `mail/toets.mjs:2305` (import van `feestdag`, `SPORT`, `VRIJ`) en volgende regels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `feestdag`, `pasen` | `mail/planblok.mjs:70`, `mail/planblok.mjs:63` |
| `VRIJ`, `SPORT`, `WERKDAG` | `mail/planblok.mjs:58`, `mail/planblok.mjs:56`, `mail/planblok.mjs:33` |
