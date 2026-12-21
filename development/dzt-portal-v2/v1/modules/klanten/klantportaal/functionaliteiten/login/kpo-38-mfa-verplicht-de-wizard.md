# KPO-38 MFA is verplicht: de wizard in vier stappen

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een klant zonder code-app of passkey komt na het aanmelden alleen in de wizard: app installeren, QR scannen, code invullen, herstelcodes bewaren. Pas daarna opent Mijn DZT. Uitzetten kan niet.
- **Stand in v1:** achter de flag `klantportaal`; de eis zit in de sessie (`MFA_KLAAR`, `klantportaal/login.mjs:106`, `klantportaal/login.mjs:664`).
- **Wie:** een aangemeld account met een sessie voor de login.
- **Schermen:** inlogpagina, blok `#mfaaanbod` en het venster `mfaWizard` (`klantportaal/login.html:85-88`, `klantportaal/login.js:58-113`, `klantportaal/login.js:204`); ook vanuit Sign-in settings (`klantportaal/login.js:169-171`).
- **Routes, functie of taak:** `POST /auth/klant/mfa/start`, `POST /auth/klant/mfa/aan`, `POST /auth/klant/mfa/uit` (`server.mjs:1363`); `mfaStart`, `mfaAan`, `mfaUit` (`klantportaal/login.mjs:392-424`).
- **Regels:** start alleen als MFA uit staat; het nieuwe geheim gaat versleuteld in `totp_nieuw` (`klantportaal/login.mjs:394-397`). Aan met de eerste goede code; daarna tien nieuwe herstelcodes (`klantportaal/login.mjs:408-416`). Uit geeft altijd 403 (`klantportaal/login.mjs:421-424`). De wizard heeft geen knop Not now en Escape sluit hem niet; wel Sign out (`klantportaal/login.js:56`, `klantportaal/login.js:65`, `klantportaal/login.js:110`). Bij elke keer openen van de inlogpagina met `mfa_nodig` start de wizard (`klantportaal/login.mjs:569-570`, `klantportaal/login.js:304-305`). Audit `klantlogin.mfa_aan` (`klantportaal/login.mjs:414`).
- **Gegevens:** schrijft `klant_login` (`totp_nieuw`, `totp_geheim`, `totp_stap`), `klant_herstelcode`, `audit_event`.
- **Toets:** `klantportaal/toets-klantmail.mjs:122`, `:153`, `:191`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mfaStart`, `mfaAan`, `mfaUit`, `MFA_KLAAR` | `klantportaal/login.mjs:392`, `:403`, `:421`, `:106` |
| `mfaWizard`, `mfaNodig` | `klantportaal/login.js:58`, `klantportaal/login.js:204` |
