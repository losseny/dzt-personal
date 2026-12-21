# IDT-10 Van identiteit naar account

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke aanvraag zoekt de server het account bij de gekeurde identiteit, koppelt het bij de eerste keer en laadt de rechten.
- **Stand in v1:** aan (`server.mjs:1498`).
- **Wie:** iedereen.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `gebruiker` (`server.mjs:488-525`).
- **Regels:** Met een Access-identiteit wordt gezocht op `access_issuer` en `access_subject` (`server.mjs:498`). Staat die er niet, dan wordt gekoppeld op e-mail, alleen als het account nog geen `access_subject` heeft en niet de rol `agent` (`server.mjs:504-505`); audit `gebruiker.access_gekoppeld` met de `issuer` (`server.mjs:506`). Na het koppelen wordt nog een keer gezocht, voor twee aanvragen tegelijk (`server.mjs:509-511`). Een ander `subject` met hetzelfde e-mailadres vindt geen account (`server.mjs:498-505`). Met een sessie wordt gezocht op id (`server.mjs:514`); lokaal op e-mail (`server.mjs:516`). Een inactief account of een account met de rol `agent` geeft geen gebruiker (`server.mjs:518`). De rechten komen in een query uit `rol_permissie` en `gebruiker_uit` (`server.mjs:520-521`). `ik` bevat `id`, `email`, `naam`, `rol`, `sessie`, `lokaal`, `access` en `permissies` (`server.mjs:522-524`). `access` is alleen `true` bij een identiteit uit een Access-JWT (`server.mjs:524`). De database dwingt af dat het paar `access_issuer` en `access_subject` uniek is en samen leeg of samen gevuld (`migraties/003-identiteit-en-rechten.sql:4-5`).
- **Gegevens:** leest `gebruiker`, `rol_permissie`, `gebruiker_uit`; schrijft `gebruiker.access_issuer`, `gebruiker.access_subject` en `audit_event`.
- **Toets:** `toets.mjs:226-235` (eerste keer koppelen op e-mail, zelfde e-mail met een ander subject geweigerd, het subject is de sleutel).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `gebruiker` | `server.mjs:488` |
| De eerste koppeling | `server.mjs:499-512` |
| De rechtenquery | `server.mjs:520-524` |
| De kolommen | `migraties/003-identiteit-en-rechten.sql:3-5` |
