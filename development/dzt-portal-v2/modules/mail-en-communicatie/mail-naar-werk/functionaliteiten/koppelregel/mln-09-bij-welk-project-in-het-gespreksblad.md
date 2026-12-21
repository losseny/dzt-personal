# MLN-09 Bij welk project? in het gespreksblad en zijn keuze

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het gespreksblad toont wat de koppelregel vond: bij zeker de reden, bij twijfel de vraag Bij welk project? met kandidaten. Kiest de gebruiker zelf of ontkoppelt hij, dan komt de regel er niet meer aan.
- **Stand in v1:** aan; ook met het beleid in de schaduw geeft het gespreksblad de kandidaten (`mail/koppelregel.mjs:159-167`). `[gecontroleerd]`.
- **Wie:** wie het gesprek mag lezen (de route `GET /api/v1/threads/:id` hoort bij mail-kern).
- **Schermen:** het losse mailvenster, blok Project (`mailclient/scherm.js:98-133`).
- **Routes, functie of taak:** `koppelVoorstel` (`mail/koppelregel.mjs:159-167`) in `GET /api/v1/threads/:id` (`mail/routes.mjs:698`); `naZijnKeuze` (`mail/koppelregel.mjs:170-172`) in `POST /api/v1/threads/:id/project` (`mail/werk.mjs:103`).
- **Regels:**
  - Niets te zeggen bij geen rij, uitkomst `niets`, stand `ongedaan` of `beantwoord`; bij `gekoppeld` alleen de stand en de reden (`mail/koppelregel.mjs:161`).
  - Kandidaten: bij zeker het ene project, anders de lijst; alleen actieve, niet afgeronde projecten met hun klant; geen over = niets (`mail/koppelregel.mjs:162-166`).
  - Zijn keuze: ontkoppelen (project leeg) zet de rij op `ongedaan`, zelf kiezen op `beantwoord` (`mail/koppelregel.mjs:170-172`). Een rij die niet op `schaduw` staat, overschrijft de ronde niet meer (`mail/koppelregel.mjs:146`).
  - Het scherm vertaalt de reden naar tekst; voor `alias_meer` en `projectnaam_meer` staat geen tekst en toont het de code (`mailclient/scherm.js:100-102`, `mailclient/scherm.js:130`).
- **Gegevens:** leest `mail_koppelregel`, `project`, `klant`; schrijft `mail_koppelregel`.
- **Toets:** geen eigen toets gevonden voor `koppelVoorstel` en `naZijnKeuze` in de gelezen koppen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppelVoorstel`, `naZijnKeuze` | `mail/koppelregel.mjs:159`, `mail/koppelregel.mjs:170` |
| `koppelBlok` | `mailclient/scherm.js:103` |
