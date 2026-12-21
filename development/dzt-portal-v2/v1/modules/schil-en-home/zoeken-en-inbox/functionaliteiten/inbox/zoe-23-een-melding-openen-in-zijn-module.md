# ZOE-23 Een melding openen in zijn module

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een tik op een melding opent het item in de module waar het bij hoort. Staat die module al in beeld, dan verandert alleen het deel na het hekje; anders gaat de browser naar het adres van de module.
- **Stand in v1:** aan.
- **Wie:** wie het belletje heeft.
- **Schermen:** het venster van het belletje; via `dztInbox.kies` ook het Postvak op Home ([ZOE-30](zoe-30-haken-voor-home-postvak-en-nieuw-op-je-naam.md)).
- **Routes, functie of taak:** `open(x)` (`inbox/inbox.js:121-135`); een ongelezen regel gaat eerst op gelezen (`inbox/inbox.js:329`).
- **Regels:**
  - De app van de melding bepaalt de schil: `service` en `projecten` → `/werk`, `uren` → `/urenapp`, `learning` → `/learning`, `portaal` → `/portaal` (`inbox/inbox.js:16`). Een onbekende app krijgt `/werk` (`inbox/inbox.js:129`).
  - De apps `marketing`, `sales`, `onderweg` en `licenties` hebben geen eigen adres: zij openen op `/marketing`, `/salesapp`, `/onderweg` of `/sales`; vanaf een los adres van Service, Projecten, Uren of Learning eerst naar het portaal (`inbox/inbox.js:122-128`).
  - Staat de schil van de melding al open, of is de pagina het eigen adres van die module, dan sluit het venster en verandert alleen de hash (`inbox/inbox.js:130-131`).
  - Op het portaal blijft de gebruiker op hetzelfde adres en gaat hij naar het pad van de schil; de app `portaal` gaat naar `/` (`inbox/inbox.js:133`).
  - Op een los adres van DZT gaat hij naar het adres van de module (onbekend: dat van Service); lokaal naar het pad van de schil (`inbox/inbox.js:134`).
  - De adressen van de modules staan vast in het script (`inbox/inbox.js:14-15`).
  - Een tik direct na het vegen opent de melding niet (`inbox/inbox.js:157`, `inbox/inbox.js:329`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `open` | `inbox/inbox.js:121` |
| `ADRES`, `SCHIL` | `inbox/inbox.js:14-16` |
| `LOS` (apps zonder eigen adres) | `inbox/inbox.js:124` |
