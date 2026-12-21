# KPO-40 Passkeys: aanmelden, toevoegen en weghalen

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant voegt in Sign-in settings een passkey op zijn toestel toe (Face ID, vingerafdruk of pincode) en meldt zich daarna aan met Sign in with a passkey, zonder wachtwoord of code. Hij kan een passkey weghalen.
- **Stand in v1:** achter de flag `klantportaal`.
- **Wie:** aanmelden: iedereen met een geregistreerde passkey; toevoegen en weghalen: het account zelf met een sessie.
- **Schermen:** inlogpagina, knop `#metpasskey` als de browser het kan (`klantportaal/login.html:61`, `klantportaal/login.js:289-301`); Sign-in settings, Passkeys (`klantportaal/login.js:122-124`, `klantportaal/login.js:152-161`, `klantportaal/login.js:172-175`).
- **Routes, functie of taak:** `POST /auth/klant/passkey/opties`, `/passkey/in`, `/passkey/nieuw/opties`, `/passkey/nieuw`, `/passkey/weg` (`server.mjs:1359-1360`); `passkeyOpties`, `passkeyIn`, `passkeyNieuwOpties`, `passkeyNieuw`, `passkeyWeg` (`klantportaal/login.mjs:529-620`); de controle in `klantportaal/webauthn.mjs`.
- **Regels:** een passkey telt als beide factoren; verificatie op het toestel is verplicht (`klantportaal/login.mjs:533`, `klantportaal/login.mjs:530`, `klantportaal/webauthn.mjs:77-83`). Challenges staan in het geheugen van het proces, 5 minuten geldig, één keer te gebruiken, hooguit 2000 tegelijk (`klantportaal/login.mjs:96`, `klantportaal/login.mjs:159-177`). Gecontroleerd: type, challenge, origin, crossOrigin, rpId, aanwezigheid, verificatie, userHandle, handtekening en teller; algoritmen ES256, RS256 en EdDSA (`klantportaal/webauthn.mjs:4-5`, `klantportaal/webauthn.mjs:16`, `klantportaal/webauthn.mjs:100-113`). De userHandle is 32 willekeurige bytes per account, nooit het adres (`klantportaal/login.mjs:578`, `migraties/1214-klant-herstel-passkey.sql:5`). Hooguit 10 passkeys per account (`klantportaal/login.mjs:96`, `klantportaal/login.mjs:580`, `klantportaal/login.mjs:600`). Toevoegen en weghalen vragen de code uit de app, of zonder MFA het wachtwoord; een fout telt mee voor het slot (`klantportaal/login.mjs:221-240`, `klantportaal/login.mjs:576`, `klantportaal/login.mjs:613`). Aanmelden met een passkey kan alleen als het account een wachtwoord en een `webauthn_id` heeft (`klantportaal/login.mjs:540-542`). Audit `sessie.ingelogd` (via passkey), `klantlogin.passkey_toegevoegd`, `klantlogin.passkey_weg` (`klantportaal/login.mjs:549`, `:604`, `:615`).
- **Gegevens:** schrijft `klant_passkey`, `klant_login` (`webauthn_id`, teller), `sessie`, `audit_event`.
- **Toets:** `klantportaal/toets-login.mjs:161`, `klantportaal/toets-login.mjs:210`; `klantportaal/toets-webauthn.mjs:1-2`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `passkeyOpties`, `passkeyIn`, `passkeyNieuwOpties`, `passkeyNieuw`, `passkeyWeg` | `klantportaal/login.mjs:529`, `:534`, `:574`, `:590`, `:611` |
| `nieuweChallenge`, `neemChallenge`, `bevestig` | `klantportaal/login.mjs:162`, `:169`, `:221` |
| `controleerRegistratie`, `controleerAanmelding` | `klantportaal/webauthn.mjs:86`, `klantportaal/webauthn.mjs:100` |
