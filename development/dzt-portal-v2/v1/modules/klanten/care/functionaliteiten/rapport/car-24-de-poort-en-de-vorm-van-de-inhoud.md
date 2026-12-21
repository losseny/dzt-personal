# CAR-24 De poort en de vorm van de inhoud

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alles wat het scherm of het model als inhoud stuurt, wordt teruggebracht tot bekende velden met een maximum. Vóór Gecontroleerd en Goedkeuren houdt een poort tegen wat niet naar de klant mag.
- **Stand in v1:** aan (`care/rapport.mjs:236-276`). `[gecontroleerd]`.
- **Wie:** geen recht; gebruikt door CAR-20, CAR-23, CAR-25 en CAR-26.
- **Schermen:** de lijst "Eerst aanpassen voordat het op Gecontroleerd kan" (`care/rapport-scherm.js:115`).
- **Routes, functie of taak:** `schoon` (`care/rapport.mjs:238-256`), `keur` (`care/rapport.mjs:264-272`), `keurKlanten` (`care/rapport.mjs:273-276`), `poort` (`care/rapport.mjs:498`).
- **Regels:** `schoon` maakt witruimte enkel en kapt af: onder meer opening 700, vier cijfers, zes regels "wat we deden" van 300, 40 opgeloste meldingen, 16 statusregels, 14 werkpunten, 5 punten van de klant (`care/rapport.mjs:241-254`); een onbekende vorm wordt `u`, een onbekende stand `ok` (`care/rapport.mjs:241`, `care/rapport.mjs:250`); een foto wordt nooit bewaard (`care/rapport.mjs:248`). `keur` zoekt in de hele inhoud, behalve het contactveld van het team, naar een ticketnummer (`SER-`, `PRO-`, `DEV-`), een IP-adres, `wachtwoord:` of `password:`, "nog te verifi" en een bedrag (`care/rapport.mjs:258-259`, `care/rapport.mjs:265`). Verder: lege opening, lege "wat we deden", niet precies vier cijfers met label en getal, een werkpunt zonder eigenaar, een opgeloste melding zonder oplossing (`care/rapport.mjs:266-270`). `keurKlanten` zoekt met `klantInTekst` de naam van een andere klant, na het weghalen van de eigen klantnaam (`care/rapport.mjs:273-276`).
- **Gegevens:** `keurKlanten` leest `klant` via `klantInTekst` (`hulp.mjs`, niet gelezen).
- **Toets:** `care/toets-rapport.mjs:55`, `care/toets-rapport.mjs:187`.
- **Zekerheid:** `[gecontroleerd]`; `klantInTekst` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schoon`, `VERBODEN`, `keur`, `keurKlanten`, `poort` | `care/rapport.mjs:238`, `care/rapport.mjs:258`, `care/rapport.mjs:264`, `care/rapport.mjs:273`, `care/rapport.mjs:498` |
