# INK-03 Betaald als het label weg is

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een factuur waarvan het gesprek in Gmail het label `Administratie/- Niet betaalde Facturen` kwijt is, zet de labelronde op
  Betaald met de datum van die ronde. Staat het label nog aan terwijl de rij al op Betaald staat, dan komt er alleen een melding.
- **Stand in v1:** als INK-02 (sleutel `inkoopfactuur`).
- **Wie:** geen gebruiker; de taak `inkoop-label` of Nu verversen.
- **Schermen:** het overzicht toont "betaald: label weg op …" en de melding "Label staat nog aan in de mail" (`sales/schermen.js:1743`,
  `sales/schermen.js:1574`).
- **Routes, functie of taak:** `labelRonde`, het deel label weg (`inkoop/inkoop.mjs:154-163`).
- **Regels:**
  - Vangnet: geeft Gmail geen enkel gesprek terug terwijl er drie of meer open rijen met een Gmail-gesprek zijn, dan stopt de ronde met
    `leeg_verdacht` en zet niets op Betaald (`inkoop/inkoop.mjs:124-125`).
  - Label weg: `status` `betaald`, `betaald_op` nu, `betaald_door` leeg, `betaald_bron` `label`, alleen voor rijen die nog niet betaald
    zijn en waarvan de server de labels niet zelf verplaatste (`label_verplaatst_op IS NULL`) (`inkoop/inkoop.mjs:157-158`).
  - Daarna plant de ronde de Exact-mail voor die rijen met bron `label` (INK-16; `inkoop/inkoop.mjs:161`).
  - De melding `label_nog_aan` gaat uit zodra het label weg is (`inkoop/inkoop.mjs:162`).
  - Label nog aan bij een rij op Betaald: `label_nog_aan` wordt waar; de status verandert niet (`inkoop/inkoop.mjs:131-133`).
  - Een schaduwrij wordt ook op Betaald gezet; de WHERE sluit schaduw niet uit (`inkoop/inkoop.mjs:157-158`). `[gecontroleerd]`
- **Gegevens:** schrijft `inkoopfactuur`, `inkoop_exact`.
- **Toets:** `inkoop/toets.mjs:284-300` (vangnet, label weg, melding).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Vangnet `leeg_verdacht` | `inkoop/inkoop.mjs:125` |
| Label weg naar Betaald | `inkoop/inkoop.mjs:155-163` |
| `planExact` | `inkoop/exact.mjs:34` |
