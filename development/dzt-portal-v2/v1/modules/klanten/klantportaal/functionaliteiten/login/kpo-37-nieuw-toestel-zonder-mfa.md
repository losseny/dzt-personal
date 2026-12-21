# KPO-37 Een nieuw toestel zonder MFA: code per mail en bekend toestel

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een account zonder code-app is een bekend toestel genoeg; een nieuw toestel krijgt eerst een code per mail en wordt daarna 30 dagen onthouden. Omdat MFA verplicht is, opent zo'n sessie het portaal zelf niet, alleen de login met de wizard (KPO-38).
- **Stand in v1:** achter de flag `klantportaal`; de mail achter `klantlogin.mail` (false).
- **Wie:** een klantaccount zonder `totp_geheim`.
- **Schermen:** inlogpagina, veld `#mailcodeveld` (`klantportaal/login.html:58`, `klantportaal/login.js:250-256`).
- **Routes, functie of taak:** `POST /auth/klant/in` met `mailcode` (`klantportaal/login.mjs:487-494`); `toestelBekend`, `toestelOnthouden` (`klantportaal/login.mjs:242-252`).
- **Regels:** het toestelcookie `__Host-dzt_toestel` is 32 willekeurige bytes; in `klant_toestel` alleen de SHA-256, 30 dagen (`klantportaal/login.mjs:110-111`, `klantportaal/login.mjs:247-251`; bestaande toestellen ingekort in `migraties/1612-klanttoestel-30-dagen.sql:4`). Zonder mail mogelijk (te veel dit uur) 429 met die reden; na 10 foute codes 429 (`klantportaal/login.mjs:491-493`, `klantportaal/login.mjs:522-523`); beide alleen na een goed wachtwoord (`klantportaal/login.mjs:116-119`). Verlopen toestellen van het account gaan weg bij een nieuw (`klantportaal/login.mjs:249`).
- **Gegevens:** leest en schrijft `klant_toestel`, `klant_mailcode`, `klant_mail`, `inlog_fout`.
- **Toets:** `klantportaal/toets-klantmail.mjs:128`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toestelBekend`, `toestelOnthouden`, `TOESTEL_KOEK` | `klantportaal/login.mjs:242`, `:247`, `:111` |
| `TEKST.toestel` | `klantportaal/klantmail.mjs:38` |
