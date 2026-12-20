# PRF-17 Dashboard: reistijd voor de eigenaar

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet op zijn eigen dashboard wanneer hij moet vertrekken naar zijn eerstvolgende zakelijke afspraak met een plek, met de reistijd, de file en een knop om te navigeren.
- **Stand in v1:** aan; geen flag (`kantoorscherm/routes.mjs:104-109`, `kantoorscherm/routes.mjs:122`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar; nooit het schermaccount (`kantoorscherm/routes.mjs:106`, `kantoorscherm/routes.mjs:122`).
- **Schermen:** `/dashboard`, de strook boven de agenda (`kantoorscherm/scherm.html:61`, `kantoorscherm/scherm.js:67-77`).
- **Routes, functie of taak:** `GET /api/dashboard`, het veld `reis`; `reis` (`kantoorscherm/routes.mjs:104-109`); `reisVoorScherm` (`kantoorscherm/routes.mjs:65-70`).
- **Regels:** De meting komt van `vertrek().doel` en `vertrek().meet`, die de server uit de routes van de dag haalt (`server.mjs:939`, `kantoorscherm/routes.mjs:103-107`). Geen strook zonder doel, bij een privé-afspraak, bij een fout, zonder vertrekadvies of als de afspraak al begonnen is (`kantoorscherm/routes.mjs:66`). Het antwoord bevat het tijdstip van de afspraak, de reistijd, de file (alleen vanaf `FILE_MIN`), het vertrek als tijd of `nu`, of het naar kantoor is, de bron en de navigatielink; geen titel en geen plek (`kantoorscherm/routes.mjs:68-69`). Een fout komt alleen als code in het log (`kantoorscherm/routes.mjs:108`).
- **Gegevens:** geen eigen gegevens; de meting hoort bij de module vandaag-en-dag.
- **Toets:** `kantoorscherm/toets.mjs:10`.
- **Zekerheid:** `[gecontroleerd]`; `vertrek.doel` en `vertrek.meet` (`dag/routes.mjs`) zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `reis`, `reisVoorScherm` | `kantoorscherm/routes.mjs:104`, `kantoorscherm/routes.mjs:65` |
| `reis` in het scherm | `kantoorscherm/scherm.js:67` |
| `vertrek` in de server | `server.mjs:939` |
