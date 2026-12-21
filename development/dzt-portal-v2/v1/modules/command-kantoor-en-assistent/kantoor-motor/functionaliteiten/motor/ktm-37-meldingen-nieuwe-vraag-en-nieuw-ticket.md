# KTM-37 Meldingen: nieuwe vraag en nieuw ticket

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de secretaris meldt in haar gesprek elke nieuwe vraag uit DZT Mail ("Zal ik een antwoord klaarzetten?"); support meldt elk nieuw ticket.
- **Stand in v1:** achter de flag `kantoor.meldingen` (beginwaarde false, `migraties/201-kantoor.sql:62`; `kantoor/motor.mjs:1049`) en alleen als de motor draait (`kantoor/motor.mjs:1192`, `kantoor/motor.mjs:1199-1201`). `[gecontroleerd]`
- **Wie:** het systeem.
- **Schermen:** het gesprek van de secretaris en van support; open voorstellen van de secretaris ook in het gesprek met Chief (KTM-14).
- **Routes, functie of taak:** `meldRonde` (`kantoor/motor.mjs:1048-1163`), elke 60 s vanuit de motor (`kantoor/motor.mjs:1199-1204`); `meldingVanSecretaris` (`kantoor/kern.mjs:859-865`).
- **Regels:** één melding per gesprek per versie en per ticket (`kantoor_gemeld`, `kantoor/motor.mjs:1065`, `kantoor/motor.mjs:1113`). De eerste keer per soort alleen onthouden, niet melden (`kantoor/motor.mjs:1052`, `kantoor/motor.mjs:1057`, `kantoor/motor.mjs:1111`). Een vraag zonder vraagtekst of versie wordt overgeslagen (`kantoor/motor.mjs:1064`). Al afgehandeld (meestal alleen-Cc): wel onthouden, niet als nieuwe vraag melden (`kantoor/motor.mjs:1058-1060`). Staat het recht `concept` van de secretaris uit, dan een melding zonder knop (`kantoor/motor.mjs:1061-1062`, `kantoor/motor.mjs:1068`). De tickets komen uit Linear of, met `werk.schrijver` aan, uit `werkitem` (`kantoor/bronnen.mjs:35-37`). In het log alleen tellingen (`kantoor/motor.mjs:1203`).
- **Gegevens:** schrijft `kantoor_gemeld` (soorten `vraag` en `linear`), `kantoor_bericht`; leest `kantoor_recht`.
- **Toets:** `kantoor/toets.mjs:420`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meldRonde`, `meldingVanSecretaris`, `leesVragen`, `leesLinear` | `kantoor/motor.mjs:1048`, `kantoor/kern.mjs:859`, `kantoor/bronnen.mjs:65`, `kantoor/bronnen.mjs:32` |
