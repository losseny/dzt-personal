# CHT-22 Focus zien in de chat

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie een gesprek met één collega opent die in focus zit, ziet vooraf "<voornaam> zit in focus tot HH:MM. Je bericht komt daarna." met de knop Dringend.
- **Stand in v1:** achter de flag `teambord` (false): focus komt alleen van een collega die het bord heeft (`teambord/routes.mjs:117`).
- **Wie:** elk lid van een gesprek met één collega (`chat/routes.mjs:210`).
- **Schermen:** de regel boven het schrijfvak in het gesprek (`werk/scherm.js:4674-4681`, `werk/scherm.js:4689`).
- **Routes, functie of taak:** `focusVan` (`teambord/routes.mjs:114-123`), aangeroepen in `GET /api/chat/:id` zonder `na` (`chat/routes.mjs:209-211`).
- **Regels:**
  - Alleen bij het openen, niet bij het verversen (`chat/routes.mjs:209-210`).
  - Alleen in een gesprek zonder naam met precies twee leden (`ander`, `chat/routes.mjs:51-52`).
  - De collega moet actief zijn en het bord hebben (`teambord/routes.mjs:117`).
  - Een eigen lopende rij beslist: is die `focus`, dan focus tot `tot`; is het een andere modus, dan geen focus, ook als de agenda een focusblok heeft (`teambord/routes.mjs:118-119`).
  - Zonder eigen rij: een lopend focusblok uit de agenda, alleen als de agenda bij zijn e-mailadres hoort (`teambord/routes.mjs:120-122`).
  - Het antwoord geeft alleen voornaam en tijd (`chat/routes.mjs:211`).
  - Versturen blijft gewoon mogelijk; de chat stuurt geen push (`teambord/routes.mjs:13`).
- **Gegevens:** leest `gebruiker`, `teambord_modus`, `feature_flag`; de agenda via de functie `agenda` die `server.mjs:652` meegeeft.
- **Toets:** `teambord/toets.mjs:93` (de focus vooraf in de chat).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `focusVan` | `teambord/routes.mjs:115` |
| Focus in `GET /api/chat/:id` | `chat/routes.mjs:210` |
| De regel in het scherm | `werk/scherm.js:4675` |
