# Identiteit: herkomst

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten staan zo in de bron. Staat er niet bij wie: `[onbekend]`.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 5 oktober 2026 | `[onbekend]` | waarneming | De keuring van de Access-JWT is een kopie in JavaScript van code uit een ander project, met dezelfde regels | `access.mjs:3` |
| 13 oktober 2026 | Dennie | gezegd | "accounts per persoon, niet iedereen hoeft bij de facturen": de rol geeft de rechten, per persoon kan een module uit | `migraties/018-toegang-per-persoon.sql:1-2`; `CLAUDE.md` (Declaraties (module 3B) en toegang per persoon) |
| 14 oktober 2026 | Dennie | besluit | "bouw de Google-login", naast Cloudflare Access. Bij dat besluit: inloggen met Google voor accounts in het eigen domein; geen passkeys, wachtwoorden of code per mail | `migraties/401-google-login.sql:1`; `google-login.mjs:2`; `docs/onderzoek-eigen-login.md` (Aanleiding en besluiten) |
| 14 oktober 2026 | `[onbekend]` | besluit | Het portaal heet DZT Command op `app.`; het oude adres blijft werken met dezelfde Access-app | `server.mjs:224-225` |
| 15 oktober 2026 | `[onbekend]` | regel | Een tweede admin wijzigt het account van de eigenaar niet | `toets.mjs:423` |
| 23 oktober 2026 | `[onbekend]` | besluit | Het agent-account voor de koppeling op afstand: eigen rol, vaste rechten in de code, begint inactief | `server.mjs:369-374`; `migraties/951-scherm.sql:15-18`; `CLAUDE.md` (regel 1714, Agent-account) |
| 27 oktober 2026 | Dennie | besluit | "Stagiair mét uren": de rol stagiair krijgt naast Learning de routes van zijn eigen urenweek | `server.mjs:325-326` |
| 29 oktober 2026 | `[onbekend]` | besluit | De rol techlead komt erbij met de rechten van manager; in de migratie staan namen van medewerkers (niet overgenomen) | `migraties/1014-rollen-team.sql:1-4` |
| 30 oktober 2026 | Dennie | besluit | Het adres voor tickets heet `service.` in plaats van `support.` | `server.mjs:247` |
| 4 november 2026 | Dennie | gezegd | "met z'n allen er al in gaan werken": het portaal op `portal.` met een eigen Access-app | `server.mjs:259-261` |
| 8 november 2026 | Dennie | besluit | "Ja partner rol met project portaal" | `server.mjs:338`; `migraties/1139-partner.sql:1` |
| 11 november 2026 | Dennie | besluit | "Eigen rol, alleen Marketing" | `server.mjs:346` |
| 12 november 2026 | `[onbekend]` | besluit | Sales bestaat op het portaal alleen voor de eigenaar, met een slot dat standaard dicht is | `server.mjs:262-265` |
| 17 november 2026 | Dennie | besluit | Het kantoorscherm krijgt een "Eigen schermaccount" | `migraties/1196-kantoorscherm.sql:1-3` |
| 18 november 2026 | `[onbekend]` | besluit | `mijn.` zonder Cloudflare Access, met een eigen login | `server.mjs:354-355` |
| 19 november 2026 | `[onbekend]` | regel | Een account zonder actieve toegang krijgt de pagina die de kopieën van het toestel haalt | `opslot.js:1-4`; `server.mjs:1500-1503`; `CLAUDE.md` (regels 2280-2302) |
| 24 november 2026 | Dennie | gezegd | "er gaan nog steeds dingen naar dzt command, dat moeten we echt uitfaseren": Command op het portaal onder `/command` | `server.mjs:1399-1401` |
| 25 november 2026 | Dennie | besluit | "alles wat betreft geld is alleen voor mijn ogen" en op de vraag wie nog: "Alleen ik" | `server.mjs:320-321` |
| 18 december 2026 | Dennie | besluit | Het tweede slot van het eigenaarsaccount: "1", alles volgens advies. Reden in de bron: wie Cloudflare Access beheert, kan een identiteit met het adres van de eigenaar opgeven | `eigenaarslot/slot.mjs:2-6`; `migraties/1530-eigenaar-slot.sql:1-2`; `server.mjs:1511-1515` |
| 18 december 2026 | Dennie | besluit | De koppeling op afstand kent de Sales-tools niet meer: "1" | `server.mjs:386-387` |
| 19 december 2026 | Dennie | besluit | "Bouw alles volgens advies": de rechten van de rol techlead vastgelegd in een migratie, nadat ze rechtstreeks in de productiedatabase waren gezet | `migraties/1560-techlead-rechten.sql:1-6` |
| 20 december 2026 | Dennie | besluit | "alles volgens advies": de rol admin of techlead kent alleen de eigenaar toe | `server.mjs:395-396`; `CLAUDE.md` (regel 4003, Rollen) |
| 20 december 2026 | Dennie | gezegd | "1 maar alles van command moet naar de portal": wat een rol op `app.` van Sales leest, leest hij ook op het portaal | `server.mjs:310-313` |

De plannen waar de code naar verwijst (onder meer het plan van het tweede slot, `eigenaarslot/slot.mjs:2`) staan buiten de repo en zijn niet gelezen.
