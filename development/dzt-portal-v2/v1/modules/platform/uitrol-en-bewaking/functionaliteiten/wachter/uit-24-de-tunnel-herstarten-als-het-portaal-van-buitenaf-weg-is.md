# UIT-24 De tunnel herstarten als het portaal van buitenaf weg is

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** antwoordt de server lokaal wel maar het adres van buitenaf twee keer niet, dan stopt en start de wachter de geplande taak `Ketting Tunnel`.
- **Stand in v1:** aan, onder dezelfde voorwaarde als UIT-23.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; regels in `logs/wachter.log`.
- **Routes, functie of taak:** geen route; `ronde` (`wachter.mjs:376-382`).
- **Regels:**
  - Van buitenaf ok is een status onder 500 op `https://mijn.dztechnologies.dev/` zonder de doorverwijzing te volgen, binnen 15.000 ms (`wachter.mjs:307-309`). Het commentaar geeft als reden dat het adres van het portaal ook zonder tunnel een 302 van Cloudflare Access geeft (`wachter.mjs:308`).
  - Twee keer proberen met 30.000 ms ertussen (`wachter.mjs:376`).
  - Dan `schtasks /end` op `Ketting Tunnel`, 3000 ms wachten, `schtasks /run`, 20.000 ms wachten en één keer opnieuw meten (`wachter.mjs:378-381`).
  - Het log krijgt `tunnel_weg` en `hersteld` of `niet_hersteld` (`wachter.mjs:377`, `wachter.mjs:381`).
  - Deze tak loopt alleen als de server lokaal antwoordt (`else if`, `wachter.mjs:376`).
  - De taak `Ketting Tunnel` wordt niet door een script in de repo geregistreerd; `scripts/taak-uren.ps1` maakt alleen de twee taken van UIT-01.
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ronde`, deel 2 | `wachter.mjs:376-382` |
| `buitenOk` | `wachter.mjs:309` |
