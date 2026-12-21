# CHT-03 Een gesprek beginnen

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gesprek met één collega openen (bestaat het al, dan krijg je hetzelfde gesprek) of een groep met een naam maken.
- **Stand in v1:** aan.
- **Wie:** teamlid (CHT-01); alle gekozen collega's moeten ook teamlid zijn.
- **Schermen:** het blad Nieuw gesprek met vinkjes en een veld voor de naam (`nieuwGesprekBlad`, `werk/scherm.js:4569-4577`); de knop Bericht op een tegel van het teambord (`portaal/portaal.js:1385-1388`, CHT-26); Vraag door bij feedback opent of maakt het gesprek met die collega (`portaal/portaal.js:1655-1663`, module van de feedback).
- **Routes, functie of taak:** `POST /api/chat` met `{ met: [id, …], naam? }` (`chat/routes.mjs:170-189`).
- **Regels:**
  - `met`: 1 tot 20 unieke geldige ids, niet de aanvrager zelf (`chat/routes.mjs:172-173`).
  - `naam`: hooguit 80 tekens na trim; met meer dan één collega is een naam verplicht (`chat/routes.mjs:174-176`); de database eist 1 tot 80 tekens (`migraties/1081-chat.sql:7`).
  - Elke gekozen collega moet aan `TEAM` voldoen, anders 400 `onbekende collega` (`chat/routes.mjs:177`).
  - Zonder naam: een slot op het paar tot het einde van de transactie (`pg_advisory_xact_lock`) en daarna het bestaande gesprek zonder naam met precies deze twee leden teruggeven (`chat/routes.mjs:178-184`).
  - Met één collega en een naam ontstaat een nieuwe groep van twee met die naam (`chat/routes.mjs:176`, `chat/routes.mjs:178`, `chat/routes.mjs:185`).
  - Nieuw gesprek: één rij in `chat_gesprek` en een rij in `chat_lid` per lid, de aanvrager erbij (`chat/routes.mjs:185-186`).
  - Een gesprek krijgt na het maken geen nieuwe leden; er is ook geen route om eruit te gaan of een gesprek te wissen (`chat/routes.mjs:5`; geen route daarvoor in `chat/routes.mjs:103-302`).
  - Audit `chat.gesprek` met alleen het aantal leden (`chat/routes.mjs:187`).
- **Gegevens:** schrijft `chat_gesprek`, `chat_lid`, `audit_event`; leest `gebruiker`.
- **Toets:** `chat/toets.mjs:41` (hetzelfde gesprek, ook van de andere kant), `chat/toets.mjs:93` (foute invoer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/chat'`, het slot op het paar | `chat/routes.mjs:170`, `chat/routes.mjs:180` |
| `nieuwGesprekBlad` | `werk/scherm.js:4569` |
