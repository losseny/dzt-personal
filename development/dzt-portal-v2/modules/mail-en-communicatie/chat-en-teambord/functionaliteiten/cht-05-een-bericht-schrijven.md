# CHT-05 Een bericht schrijven

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een tekstbericht in een gesprek plaatsen; je eigen bericht staat er meteen, grijs tot de server het heeft.
- **Stand in v1:** aan.
- **Wie:** lid van het gesprek (CHT-01).
- **Schermen:** het schrijfvak onder het gesprek en in een draadje (`chatSchrijf`, `werk/scherm.js:4533-4552`; `plaats`, `werk/scherm.js:4602-4608`).
- **Routes, functie of taak:** `POST /api/chat/:id` met `{ tekst, ouder? }` (`chat/routes.mjs:288-300`). Dezelfde route dient ook CHT-06, CHT-09, CHT-10, CHT-11 en CHT-23; welk deel, bepaalt het veld in het verzoek (`chat/routes.mjs:259`, `chat/routes.mjs:269`, `chat/routes.mjs:278`, `chat/routes.mjs:287`).
- **Regels:**
  - Tekst van 1 tot 4000 tekens na trim; de trim wordt opgeslagen (`chat/routes.mjs:288`, `chat/routes.mjs:292`); de database eist hetzelfde (`migraties/1081-chat.sql:22`).
  - Na het schrijven verdwijnt de schrijver uit "is aan het typen" (`chat/routes.mjs:293`).
  - De trigger `chat_bericht_inbox` zet `laatste` van het gesprek en `gelezen_tot` van de schrijver; daarna maakt hij de inbox-regels (CHT-07, CHT-08) (`migraties/1207-chat-noemen.sql:6-21`).
  - Bij het schrijven kan het opruimen lopen (CHT-12) (`chat/routes.mjs:296-299`).
  - Geen audit voor een bericht (`chat/routes.mjs:288-300`); er gaat niets naar een model (`chat/routes.mjs:4`).
  - Antwoord: `{ id }` als tekst (`chat/routes.mjs:300`).
  - Scherm: Enter verstuurt op een toestel met een fijne aanwijzer, Shift+Enter is een nieuwe regel; op de telefoon is Enter een nieuwe regel (`werk/scherm.js:4550`). Het veld groeit tot 200 px (`werk/scherm.js:4537`). Mislukt het versturen, dan gaat het voorlopige bericht weg en komt de tekst terug in het veld (`werk/scherm.js:4606-4607`).
  - Een bericht wijzigen of wissen kan niet: er is geen route voor (`chat/routes.mjs:103-302`).
- **Gegevens:** schrijft `chat_bericht`; via de trigger `chat_gesprek`, `chat_lid`, `inbox`.
- **Toets:** `chat/toets.mjs:41`, `chat/toets.mjs:93` (foute invoer), `chat/toets.mjs:316` (de audit heeft geen tekst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/chat/:id'` (tekst) | `chat/routes.mjs:288` |
| `chatSchrijf`, `plaats`, `voorlopig` | `werk/scherm.js:4533`, `werk/scherm.js:4602`, `werk/scherm.js:4527` |
| `chat_bericht_inbox` | `migraties/1207-chat-noemen.sql:6` |
