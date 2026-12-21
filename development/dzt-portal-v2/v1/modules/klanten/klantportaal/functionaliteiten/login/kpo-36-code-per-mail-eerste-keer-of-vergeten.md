# KPO-36 Eerste keer of wachtwoord vergeten: een code per mail

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant vult zijn adres in en krijgt een code van zes cijfers per mail. Met die code en een nieuw wachtwoord is het account ingesteld of hersteld en is hij aangemeld; andere sessies gaan dicht. Staat MFA aan, dan blijft de code uit de app of een herstelcode nodig.
- **Stand in v1:** achter de flag `klantportaal` (`server.mjs:1367`); de mail zelf achter `klantlogin.mail` (false, KPO-44).
- **Wie:** een actief klantaccount met toegang (`klantportaal/login.mjs:103`, `klantportaal/login.mjs:323`).
- **Schermen:** inlogpagina, link "First time or forgot your password?", formulieren `#codevraag` en `#nieuwww` (`klantportaal/login.html:62-84`, `klantportaal/login.js:260-288`).
- **Routes, functie of taak:** `POST /auth/klant/code` en `POST /auth/klant/mailcode` (`server.mjs:1363`); `codeVragen` en `metMailcode` (`klantportaal/login.mjs:315-389`).
- **Regels:** het antwoord op een codevraag is altijd `{ ok: true }`, ook voor een onbekend adres of een volle teller; het duurt minstens 300 ms (`klantportaal/login.mjs:122-123`, `klantportaal/login.mjs:315-334`). De code: 6 cijfers, 10 minuten, hooguit 5 foute pogingen, alleen de SHA-256 (`klantportaal/login.mjs:110`, `klantportaal/login.mjs:254-276`). Na 10 foute codes in 24 uur over alle codes heen gaat de coderoute dicht tot de volgende dag of een nieuwe uitnodiging (`klantportaal/inlogfout.mjs:19-22`, `klantportaal/login.mjs:255`, `klantportaal/login.mjs:268`). Het nieuwe wachtwoord wordt vóór de transactie gehasht (`klantportaal/login.mjs:343-345`). Een bekend en een onbekend adres krijgen dezelfde fout (`klantportaal/login.mjs:352-355`). Met MFA: eerst `{ stap: 'mfa' }`, de mailcode blijft dan geldig; een foute code uit de app kost een poging op de mailcode (`klantportaal/login.mjs:356-372`). Gelukt: wachtwoord gezet, link gewist, sessies op dit adres weg, een nieuwe sessie en een bekend toestel (`klantportaal/login.mjs:374-382`). Zonder MFA start daarna de wizard (`klantportaal/login.js:283-286`). Audit `klantlogin.mailcode` en `sessie.ingelogd` (`klantportaal/login.mjs:380-381`).
- **Gegevens:** schrijft `klant_login`, `klant_mailcode`, `klant_mail`, `inlog_fout`, `klant_herstelcode`, `sessie`, `klant_toestel`, `audit_event`.
- **Toets:** `klantportaal/toets-klantmail.mjs:101`, `:111`, `:174`, `:178`, `:225`, `:230`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `codeVragen`, `metMailcode` | `klantportaal/login.mjs:315`, `klantportaal/login.mjs:340` |
| `mailcodeMaken`, `mailcodeKeuren` | `klantportaal/login.mjs:254`, `klantportaal/login.mjs:265` |
| `codesDicht`, `telFout` | `klantportaal/inlogfout.mjs:19`, `klantportaal/inlogfout.mjs:14` |
