# CMD-44 Spraak verbeteren

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na de spraakherkenning van de browser zet de app vakwoorden, namen en klantnamen terug in hun vaste vorm, zonder model. Ook
  "notities dubbele punt" vooraan wordt "notities: ".
- **Stand in v1:** aan in `jedag.js`; gebruikt door de microfoon van het Kantoor en het gesprek (`kantoorMicrofoon`, module kantoor-motor,
  `app.js:9978-9988`, `app.js:10009`).
- **Wie:** wie de microfoon gebruikt.
- **Schermen:** waar `kantoorMicrofoon` staat.
- **Routes, functie of taak:** `SPRAAK_VAST`, `klank`, `afstand`, `spraakTermen`, `spraakCorrigeer` (`jedag.js:800-852`); klantnamen
  uit `/api/klanten` (`app.js:9970`, `app.js:9978-9986`).
- **Regels:**
  - Per term een klanksleutel; een los woord alleen bij een exact gelijke sleutel vanaf 3 tekens, met afstand 1 pas vanaf 8; twee tot
    vier woorden samen met afstand 1 vanaf 6 (`jedag.js:802-805`, `jedag.js:834`).
  - Afkortingen van klantnamen vanaf 3 letters, nooit DZT (`jedag.js:823-827`).
  - Gespelde letters mogen het verkeerd gehoorde woord ervoor meenemen (`jedag.js:844-846`).
  - De vaste lijst bevat namen van collega's en klanten (`jedag.js:807-808`; namen niet overgenomen).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:1503-1507` en verder.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SPRAAK_VAST`, `klank`, `afstand` | `jedag.js:807-822` |
| `spraakTermen`, `spraakCorrigeer` | `jedag.js:824-852` |
| Gebruik | `app.js:10009` |
