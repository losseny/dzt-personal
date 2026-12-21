# PUI-26 Het rapport lezen en akkoord geven

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** binnen de sessie leest de ontvanger het vastgelegde rapport op de pagina en geeft akkoord met zijn naam en een vinkje; daarna staat er een nieuwe versie van het rapport met het akkoord in Reports.
- **Stand in v1:** publiek, na de code (PUI-25). `[gecontroleerd]`.
- **Wie:** wie een geldige sessie heeft (`oplevering/akkoord.mjs:94-101`).
- **Schermen:** stap 3 op `/oplevering-akkoord`: het rapport in een eigen schaduw-DOM zonder script, het vak Akkoord met naam en vinkje, of Akkoord gegeven (`oplevering/akkoord.js:54-78`).
- **Routes, functie of taak:** `POST /api/opleverakkoord/rapport` en `POST /api/opleverakkoord/akkoord` (`server.mjs:1391`); `publiek.rapport` (`oplevering/akkoord.mjs:184-189`), `publiek.akkoord` (`oplevering/akkoord.mjs:191-219`); het rapport komt uit `vastRapport` (`server.mjs:485`, `oplevering/oplevering.mjs:179-190`).
- **Regels:**
  - Het rapport is de vastgelegde stand, als HTML met het logo en de lettertypen via openbare paden (`oplevering/oplevering.mjs:187-188`).
  - Akkoord: naam 2 tot 120 tekens, het vinkje, nog geen akkoord (409) (`oplevering/akkoord.mjs:195-198`).
  - Eerst het rapport met het akkoord maken buiten de transactie, dan in de transactie de sessie opnieuw vergrendeld controleren (`oplevering/akkoord.mjs:192-206`).
  - Vastgelegd worden project, uitnodiging, klant, afronding, naam, adres, IP (hooguit 60 tekens), user-agent (hooguit 400) en tijd (`oplevering/akkoord.mjs:207-208`). Een akkoord is onveranderlijk: een trigger weigert UPDATE en DELETE (`migraties/1290-oplevering-akkoord.sql:60-62`).
  - Het nieuwe rapport komt in `klant_document` met titel `Opleverrapport <project> (akkoord)` en wordt het document van de oplevering; de sessie vervalt (`oplevering/akkoord.mjs:210-214`).
  - Audit `oplevering.akkoord` met alleen ids, zonder gebruiker (`oplevering/akkoord.mjs:215`).
  - Bij een verlopen sessie gaat de pagina terug naar stap 1 (`oplevering/akkoord.js:56`, `oplevering/akkoord.js:71`).
- **Gegevens:** schrijft `oplevering_akkoord`, `klant_document`, `oplevering`, `oplevering_uitnodiging`, `audit_event`.
- **Toets:** `oplevering/toets.mjs:259`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `metSessie`, `publiek.rapport`, `publiek.akkoord` | `oplevering/akkoord.mjs:94`, `oplevering/akkoord.mjs:184`, `oplevering/akkoord.mjs:191` |
| `stap3` | `oplevering/akkoord.js:54` |
