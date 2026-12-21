# SCH-40 Het manifest van Command voor het beginscherm

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Verplaatst (21 december 2026):** het bestand `manifest.json` hoort sinds het besluit van Losseny van 21 december 2026 bij de module command; de beschrijving staat nu in [CMD-46](../../../../command-kantoor-en-assistent/command/functionaliteiten/opbouw-en-navigatie/cmd-46-command-op-het-beginscherm-van-het-toestel.md). De tekst hieronder is de beschrijving van voor de verplaatsing.

- **Wat:** het manifest waarmee Command als app op het beginscherm van een toestel kan staan: naam, startadres, kleuren en iconen.
- **Stand in v1:** aan; geen flag (`server.mjs:1202`, `index.html:3`). `[gecontroleerd]`.
- **Wie:** wie Command opent.
- **Schermen:** Command (`index.html:3` koppelt `/manifest.json`).
- **Routes, functie of taak:** statisch `GET /manifest.json` (`server.mjs:1202`).
- **Regels:** naam en korte naam zijn `DZT Command` (`manifest.json:2-3`); `start_url`, `scope` en `id` zijn `/` (`manifest.json:4-5`, `manifest.json:30`); `display` is `standalone` (`manifest.json:6`); achtergrond en themakleur zijn `#0f2a3d` (`manifest.json:7-8`). Drie iconen: 192 en 512 als `any` en 512 als `maskable` (`manifest.json:10-28`). De andere schillen hebben een eigen manifest in hun eigen map (zie [koppelingen](../../koppelingen.md)).
- **Gegevens:** geen.
- **Toets:** `toets.mjs:2573-2574` (naam en het `maskable` icoon).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het manifest | `manifest.json:1` |
| de koppeling in de pagina | `index.html:3` |
| `STATISCH` | `server.mjs:1202` |
