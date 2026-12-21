# SRV-37 Audit schrijven en een vlag lezen

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee functies die bijna elke module gebruikt: een regel in het auditlog schrijven en de stand van een feature flag lezen.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `audit(c, ik, actie, type, id, details)` (`hulp.mjs:17-20`); `vlag(c, sleutel)` (`hulp.mjs:33`).
- **Regels:**
  - `audit` voegt een rij toe aan `audit_event` op de meegegeven verbinding, dus in de transactie van de aanroeper (`hulp.mjs:17-19`).
  - De actor is `ik.agentId` als die er is en anders `ik.id`: de koppeling staat als zichzelf in de audit (`hulp.mjs:20`).
  - Het commentaar zegt: in de details alleen id's en velden, nooit geheimen of hele documenten (`hulp.mjs:17`). De code dwingt dat niet af.
  - `audit_event` kan alleen groeien: een trigger weigert UPDATE en DELETE (`migraties/004-audit-en-idempotentie.sql:14-18`).
  - `vlag` geeft `true` alleen als de rij bestaat en `aan` waar is; een onbekende sleutel is `false` (`hulp.mjs:33`). Elke aanroep is een eigen query; er is geen geheugen.
- **Gegevens:** schrijft `audit_event`; leest `feature_flag`.
- **Toets:** `toets.mjs:437-443` (audit in dezelfde transactie), `toets.mjs:72` (de runtime-rol kan audit niet wijzigen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `audit` | `hulp.mjs:18` |
| `vlag` | `hulp.mjs:33` |
| Tabel `feature_flag` | `migraties/006-koppelingen-en-flags.sql:3` |
