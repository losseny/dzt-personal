# MLW-41 Het wachtoordeel: wacht de gebruiker nog echt?

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor externe gesprekken op Je wacht op vraagt de code het model of de gebruiker nog echt op antwoord wacht. Het oordeel kan alleen verbergen: afgerond, elders of automatisch. Twijfel is wacht; wacht wordt na twee dagen opnieuw gevraagd.
- **Stand in v1:** achter de flag `mail.weging` (beginwaarde false; `mail/wachten.mjs:62`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** het oordeel staat in Je wacht op (MLW-40).
- **Routes, functie of taak:** `wachtRonde` (`mail/wachten.mjs:61-122`) in de taak `mail-weging` (`server.mjs:1909-1910`).
- **Regels:** hooguit `DAG_MAX` (6) aanroepen per dag, `PER_AANROEP` (6) gesprekken per aanroep (`mail/wachten.mjs:16`, `mail/wachten.mjs:64`, `mail/wachten.mjs:86`). Alleen gesprekken van een mailbox met een verbonden koppeling, van de laatste veertien dagen, nog niet beoordeeld voor dit laatste bericht of `wacht` van minstens twee dagen geleden (`mail/wachten.mjs:70-77`). Nooit privé gewogen, een reisgesprek of de vaste privétoets (`mail/wachten.mjs:75`, `mail/wachten.mjs:78-82`). Alleen externe gesprekken; intern blijft altijd staan (`mail/wachten.mjs:82-86`). Het model krijgt hun laatste bericht en zijn laatste bericht, elk hooguit 1500 tekens (`mail/wachten.mjs:66-67`, `mail/wachten.mjs:93-94`). Een onbekende code wordt `wacht` (`mail/wachten.mjs:116`). Het model is Haiku via de standaard van `vraagClaudeCli` (`mail/wachten.mjs:61`, `mail/weging.mjs:86`). In het log alleen tellingen (`mail/wachten.mjs:11`).
- **Gegevens:** schrijft `mail_wacht` (`migraties/116-mail-gevraagd-wachten.sql:4-9`), `mail_weging_dag.wachten`; leest `mail_threads`, `mailboxes`, `gmail_connections`, `mail_messages`, `mail_weging`.
- **Toets:** `mail/toets.mjs:708`, `mail/toets.mjs:996-1002`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wachtRonde`, `CODES` | `mail/wachten.mjs:61`, `mail/wachten.mjs:19` |
