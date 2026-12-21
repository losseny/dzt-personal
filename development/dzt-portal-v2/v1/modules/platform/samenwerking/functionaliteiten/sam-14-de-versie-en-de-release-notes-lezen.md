# SAM-14 De versie en de release notes lezen

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het portaal vraagt welke versie draait, welke release notes nieuw zijn sinds de laatste keer Gezien en wat de laatste twintig zijn.
- **Stand in v1:** aan; geen vlag (`releases/releases.mjs:18-30`). `[gecontroleerd]`.
- **Wie:** iedere ingelogde gebruiker behalve het agent-account krijgt de versie (`releases/releases.mjs:15`, `releases/releases.mjs:19-20`). De notes krijgt alleen de eigen kring: niet de rollen in `BUITEN_KRING` (`releases/releases.mjs:21`, `hulp.mjs:13-14`). Notes met `voor = eigenaar` krijgt alleen het adres van de eigenaar (`releases/releases.mjs:16`, `releases/releases.mjs:27`).
- **Schermen:** het venster Wat is er nieuw en de versieknop onder de inbox, in elke app die `inbox.js` laadt (SAM-15 en SAM-16); via de team-MCP de tool `wat_is_nieuw` (zie [koppelingen](../koppelingen.md)).
- **Routes, functie of taak:** `GET /api/releases` (`releases/releases.mjs:18-30`); ingehangen in `server.mjs:1024`. Het pad staat in de lijsten van de hosts van Learning, Uren, Werk, Sales en het portaal (`server.mjs:233`, `server.mjs:239`, `server.mjs:250`, `server.mjs:256`, `server.mjs:267`) en in de routes van de rol stagiair (`server.mjs:328`).
- **Regels:** `versie` is de versie van de laatste rij in `release`, ook als die alleen voor de eigenaar is, of `null` zonder rijen (`releases/releases.mjs:20`). Buiten de kring: `{ versie, nieuw: [], alle: [] }` (`releases/releases.mjs:21`). De lijst telt hooguit twintig rijen, nieuwste eerst (`releases/releases.mjs:27`). Een rij is nieuw als zijn id hoger is dan het id in `release_gezien` van deze gebruiker; heeft hij geen rij, dan geldt het hoogste id van de releases ouder dan zeven dagen (`releases/releases.mjs:25`). `jouw` is waar als de release een feedbackmelding van deze gebruiker noemt; de query loopt binnen `inLearning` omdat `feedback` rijbeveiliging heeft (`releases/releases.mjs:22-24`, `releases/releases.mjs:10`). Het antwoord bevat per rij `id`, `versie`, `op`, `titel`, `punten` en `jouw` (`releases/releases.mjs:12`, `releases/releases.mjs:28-29`); `voor` en de feedback-id's gaan niet mee.
- **Gegevens:** leest `release`, `release_gezien` en `feedback`.
- **Toets:** `releases/toets.mjs:27-28` (leeg), `releases/toets.mjs:46-53` (wie wat ziet), `releases/toets.mjs:65-67` (zeven dagen), `releases/toets.mjs:84-86` (`jouw`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/releases'`, `poort`, `isEig`, `VELDEN` | `releases/releases.mjs:18`, `releases/releases.mjs:15`, `releases/releases.mjs:16`, `releases/releases.mjs:12` |
| `inKring`, `BUITEN_KRING` | `hulp.mjs:14`, `hulp.mjs:13` |
| `maakReleaseRoutes` in de server | `server.mjs:1024` |
