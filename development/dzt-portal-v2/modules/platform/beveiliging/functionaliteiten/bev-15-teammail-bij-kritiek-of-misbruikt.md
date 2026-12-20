# BEV-15 Teammail bij een kritieke of misbruikte melding

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een nieuwe melding die kritiek is of misbruikt wordt en minstens één klant raakt, gaat er één mail naar elk lid van het interne team, met de termijn, de klanten met contract (met een knop Plan in) en de klanten zonder contract.
- **Stand in v1:** schaduw: achter de flag `beveiliging.teammail` (beginwaarde false, `migraties/1485-securitybot-teammail.sql:22`). Met de vlag uit of de bot niet in de stand `aan` legt de ronde alleen een rij met de stand `schaduw` vast en gaat er niets weg (`beveiliging/melding.mjs:220`, `beveiliging/melding.mjs:231-232`).
- **Wie:** ontvangers zijn de actieve accounts met een rol die `werk.gebruiken` heeft, niet de rollen agent, partner, stagiair, marketing, klant of kantoorscherm, met een adres op een vast domein (`beveiliging/melding.mjs:214-216`; het domein is niet overgenomen).
- **Schermen:** geen scherm. De knop Plan in in de mail opent het ticket in Service of anders `#beveiliging` (`beveiliging/melding.mjs:183`, `beveiliging/melding.mjs:193`).
- **Routes, functie of taak:** geen route; `teammailRonde` (`beveiliging/melding.mjs:219-247`) vanuit `beveiligingRonde` (`beveiliging/bot.mjs:234`); `teammailTekst` (`beveiliging/melding.mjs:188-211`); `teamAdressen` (`beveiliging/melding.mjs:214-216`); verzenden met `relayMail` (`werk/escalatie.mjs:102`).
- **Regels:**
  - Welke meldingen: misbruikt of ernst kritiek, hooguit 7 dagen geleden voor het eerst gezien, nog geen rij in `beveiliging_teammail` en minstens één treffer die niet de stand `nee` heeft (`beveiliging/melding.mjs:222-225`).
  - Mag er verstuurd worden maar is het geen werktijd (maandag tot en met vrijdag, geen feestdag, 08:30 tot 18:00 Nederlandse tijd), dan doet de ronde niets en legt hij niets vast: uitkomst `niet nu` (`beveiliging/melding.mjs:184`, `beveiliging/melding.mjs:221`).
  - Per melding komt er eerst een rij in `beveiliging_teammail`; bestaat die al, dan gebeurt er niets meer voor die melding (`beveiliging/melding.mjs:231-233`). Een rij met de stand `schaduw`, `mislukt` of `onbekend` leidt dus nooit alsnog tot een mail.
  - Wat er voor migratie 1485 al was, kreeg de stand `bekend` (`migraties/1485-securitybot-teammail.sql:18`).
  - Eén bericht per ontvanger (`beveiliging/melding.mjs:239`). De stand wordt `verstuurd` als elk bericht `verstuurd` teruggaf, `mislukt` als elk bericht mislukte, anders `onbekend` (`beveiliging/melding.mjs:240-241`).
  - De termijn telt vanaf de dag van de oudste treffer van de melding (`beveiliging/melding.mjs:236`).
  - Inhoud: de titel (hooguit 120 tekens), het CVE-nummer met de ernst, waarom het dringend is, de termijn in werkdagen met de uiterste datum, per klant met contract het aantal apparaten en het ticket met de knop Plan in, de klanten zonder contract met het aantal apparaten, de afspraak dat de klant pas bericht krijgt na uitvoeren en controleren (`beveiliging/melding.mjs:189-207`).
  - De log krijgt het id van de melding, de stand en aantallen (`beveiliging/melding.mjs:243`).
  - Een fout in deze stap houdt de ronde niet tegen (`beveiliging/bot.mjs:234`).
- **Gegevens:** leest `advisory`, `advisory_treffer`, `klant`, `werkitem`, `gebruiker`, `rol_permissie`, `feature_flag`; schrijft `beveiliging_teammail`.
- **Toets:** `beveiliging/toets.mjs:273-335`. De toets gebruikt een nepverzender die `verstuurd` teruggeeft (`beveiliging/toets.mjs:289`).
- **Zekerheid:** `[gecontroleerd]`; zie [knelpunten](../knelpunten.md) punt 1 over de uitkomst van de echte verzender.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `teammailRonde`, `teammailTekst`, `teamAdressen`, `TEAMMAIL`, `werktijd`, `knop` | `beveiliging/melding.mjs:219`, `beveiliging/melding.mjs:188`, `beveiliging/melding.mjs:214`, `beveiliging/melding.mjs:182`, `beveiliging/melding.mjs:184`, `beveiliging/melding.mjs:185` |
| De tabel `beveiliging_teammail` | `migraties/1485-securitybot-teammail.sql:9-15` |
| De schakelaar op de opdrachtregel | `beveiliging/bot.mjs:339-344` |
