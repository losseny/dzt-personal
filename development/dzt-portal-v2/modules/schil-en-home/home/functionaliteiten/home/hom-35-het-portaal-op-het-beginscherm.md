# HOM-35 Het portaal op het beginscherm

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een manifest waarmee het portaal als app op het beginscherm kan staan.
- **Stand in v1:** aan (`portaal/portaal.webmanifest:1-16`, `portaal/portaal.html:4`). `[gecontroleerd]`.
- **Wie:** Iedereen die de pagina opent.
- **Schermen:** Geen scherm.
- **Routes, functie of taak:** Statisch pad `/portaal.webmanifest` (`server.mjs:1195`).
- **Regels:** `start_url` en `scope` zijn `/`, de weergave is `standalone` (`portaal/portaal.webmanifest:4-7`). Drie iconen (`portaal/portaal.webmanifest:11-15`). De pagina vraagt het manifest op met `crossorigin="use-credentials"` (`portaal/portaal.html:4`).
- **Gegevens:** Geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het manifest | `portaal/portaal.webmanifest:1` |
| De link in de pagina | `portaal/portaal.html:4` |
