# KTM-17 Nieuwe mail en het team kijkt mee

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de secretaris stelt op verzoek een nieuwe mail op. Voordat het voorstel er staat, kijken sales, calculator, support, projectleider en boekhouder vanuit hun bureau of er iets mist. Na Ja komt de mail als concept in Gmail.
- **Stand in v1:** aan, onder het recht `concept` van de secretaris (`kantoor/kern.mjs:506`, `kantoor/motor.mjs:444`). `[gecontroleerd]`
- **Wie:** de eigenaar; voorgesteld door de secretaris.
- **Schermen:** het gesprek met de secretaris.
- **Routes, functie of taak:** actie `nieuwemail` (keuring `kantoor/kern.mjs:535-542`); `controle` (`kantoor/motor.mjs:526-551`); uitvoeren `maakNieuweMail` (`kantoor/motor.mjs:508-520`, `kantoor/motor.mjs:778-787`); adressen `bekendeAdressen` (`kantoor/bronnen.mjs:468-490`).
- **Regels:** het adres moet uit de lijst van de server komen: letterlijk in het bericht van de eigenaar, een actieve collega op voornaam, of iemand die eerder mailde en aan wie de eigenaar zelf mailde (label `SENT`), hooguit 10, nooit het eigen adres (`kantoor/bronnen.mjs:468-490`). Onderwerp hooguit 200, tekst hooguit `MAX_MAIL` = 3000 tekens, met de getallentoets (`kantoor/kern.mjs:466`, `kantoor/kern.mjs:538-540`). Nooit in een reeks (`kantoor/kern.mjs:674`). Het meekijken is één modelaanroep die meetelt in de daglimiet, hooguit vier opmerkingen van hooguit `MAX_OPMERKING` = 240 tekens (`kantoor/motor.mjs:540`, `kantoor/kern.mjs:466`, `kantoor/kern.mjs:906-915`); niets gevonden geeft "er mist niets" (`kantoor/motor.mjs:545`); mislukt het, dan staat dat in het antwoord (`kantoor/motor.mjs:997-1000`). Het concept: nieuw concept in het postvak van de eigenaar, tekst en ontvanger erin, dan naar Gmail, met vaste sleutels per opdracht (`kantoor/motor.mjs:508-520`, `kantoor/motor.mjs:780`). Versturen kan nooit (`kantoor/motor.mjs:214`).
- **Gegevens:** leest `gebruiker`, `mail_messages`, `mailboxes`; schrijft `kantoor_bericht`, `kantoor_teller`; via DZT Mail `mail_drafts`.
- **Toets:** `kantoor/toets.mjs:629`, `kantoor/toets.mjs:664`, `kantoor/toets.mjs:679`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bekendeAdressen`, `controle`, `keurControle`, `CONTROLEURS`, `maakNieuweMail` | `kantoor/bronnen.mjs:468`, `kantoor/motor.mjs:526`, `kantoor/kern.mjs:906`, `kantoor/kern.mjs:468`, `kantoor/motor.mjs:508` |
