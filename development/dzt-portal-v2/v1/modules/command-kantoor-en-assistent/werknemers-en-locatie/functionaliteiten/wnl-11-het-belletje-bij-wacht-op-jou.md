# WNL-11 Het belletje bij Wacht op jou

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** staat een sessie een tijd op Wacht op jou, dan krijgt de eigenaar één melding in zijn inbox die naar het bord wijst.
- **Stand in v1:** achter de flag `werknemers.belletje`, beginwaarde false (`migraties/1293-werknemers.sql:40`). Met de flag uit doet de ronde niets en geeft `ok` (`werknemers/routes.mjs:112`). De stand in productie is `[onbekend]`.
- **Wie:** alleen de eigenaar: een actieve gebruiker met het e-mailadres `EIGENAAR` en een andere rol dan `agent` (`werknemers/routes.mjs:116`, `werknemers/routes.mjs:121`, `server.mjs:2224`).
- **Schermen:** geen eigen scherm; de melding staat in de inbox met het pad `#werknemers` in de app `portaal` (`werknemers/routes.mjs:119`).
- **Routes, functie of taak:** geen route; de taak `werknemers`, elke `60e3` ms (`server.mjs:2224`); functie `werknemersRonde` (`werknemers/routes.mjs:111-124`).
- **Regels:**
  - Alleen sessies met de stand `wacht`, nog niet `gemeld` en met `wacht_sinds` ten minste 10 minuten geleden (`BELLETJE_NA_MIN`, `werknemers/kern.mjs:12`, `werknemers/routes.mjs:115`).
  - Zonder account van de eigenaar geen melding en ook geen `gemeld` (`werknemers/routes.mjs:116`).
  - De melding: soort `werknemer`, titel "Wacht op jou: " met de titel van de sessie (of "een Claude-sessie"), samen tot 300 tekens, door `Claude`, app `portaal`, pad `#werknemers` (`werknemers/routes.mjs:118-119`).
  - Eén melding per wachtbeurt: de sleutel is `werknemer:<sessie>:<wacht_sinds in seconden>` met `ON CONFLICT DO NOTHING`; daarnaast wordt `gemeld` gezet (`werknemers/routes.mjs:113-122`). Een nieuwe wachtbeurt begint met een lege `gemeld` (`werknemers/kern.mjs:84`).
  - De ronde geeft alleen een aantal terug, `belletje=<n>` (`werknemers/routes.mjs:123`).
  - De soort `werknemer` is toegevoegd aan de controle op `inbox.soort` (`migraties/1293-werknemers.sql:43-52`).
- **Gegevens:** schrijft `ai_sessie` (`gemeld`), `inbox`; leest `gebruiker`, `feature_flag`.
- **Toets:** `werknemers/toets.mjs:156-165`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werknemersRonde` | `werknemers/routes.mjs:111` |
| De taak `werknemers` | `server.mjs:2224` |
| `BELLETJE_NA_MIN` | `werknemers/kern.mjs:12` |
