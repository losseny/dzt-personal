# KPO-44 De klantmail: drie vaste mails, plafond en schaduw

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de enige mail die het systeem uit zichzelf aan een klantaccount stuurt: de uitnodiging, de code om een wachtwoord te kiezen en de code voor een nieuw toestel. Vaste teksten in de stijl van DZT; alleen de code van zes cijfers komt van buiten.
- **Stand in v1:** achter de flag `klantlogin.mail` (false, `migraties/1240-klantlogin-mail.sql:46-48`), gelezen vlak voor elke verzending (`klantportaal/klantmail.mjs:101`). Uit = de rij krijgt stand `schaduw` en er gaat niets weg.
- **Wie:** geen gebruiker: de login roept hem aan (KPO-31, KPO-36, KPO-37).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakKlantMail` met `reserveer` en `verstuur` (`klantportaal/klantmail.mjs:81-116`); `TEKST` en `maakMail` (`klantportaal/klantmail.mjs:21-78`); `naCommit` (`klantportaal/login.mjs:126-134`); de relay in `server.mjs:1760-1764`.
- **Regels:** de ontvanger is geen invoer: alleen een gebruikerId, het adres komt uit de database van een actief klantaccount met toegang (`klantportaal/klantmail.mjs:5-6`, `klantportaal/klantmail.mjs:90`). Hooguit drie per uur per account, alle soorten samen, met een rij `bezig` als reservering onder een advisory lock (`klantportaal/klantmail.mjs:16`, `klantportaal/klantmail.mjs:89-94`). Het adres wordt bij verzenden opnieuw gelezen; is de toegang weg, dan stand `mislukt` (`klantportaal/klantmail.mjs:102-104`). Uitkomst `geaccepteerd`, `mislukt` of `onbekend`, met een reden van hooguit 120 tekens (`klantportaal/klantmail.mjs:96`, `klantportaal/klantmail.mjs:107`). `naCommit` wacht tot de reservering in de database staat (20 keer per 250 ms) en verstuurt dan; anders gaat er niets weg (`klantportaal/login.mjs:124-134`). Nooit opnieuw (`klantportaal/klantmail.mjs:10`). In `klant_mail` en in een log nooit adres, code of tekst (`klantportaal/klantmail.mjs:11`, `klantportaal/klantmail.mjs:109`). De HTML is een tabel van 600 px met inline stijl en het logo van `/logo-wit.png` (`klantportaal/klantmail.mjs:49-77`). `maakMail` en `PORTAAL` worden ook door Care, Oplevering en de webofferte gebruikt (zie koppelingen).
- **Gegevens:** schrijft `klant_mail`; leest `gebruiker`, `klant_toegang`, `feature_flag`.
- **Toets:** `klantportaal/toets-klantmail.mjs:140`, `:199`, `:284`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakKlantMail`, `reserveer`, `verstuur` | `klantportaal/klantmail.mjs:81`, `:87`, `:99` |
| `TEKST`, `maakMail`, `MAIL_VLAG`, `MAX_PER_UUR` | `klantportaal/klantmail.mjs:21`, `:53`, `:15`, `:16` |
| `naCommit` | `klantportaal/login.mjs:126` |
