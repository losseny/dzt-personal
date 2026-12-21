# MLN-11 Een mailregel in het projectlog

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk bericht in een gesprek dat aan een project hangt, wordt vanzelf één regel in het projectlog: "Mail van" of "Mail aan", het onderwerp en het aantal bijlagen, met de link naar het gesprek. Nooit de inhoud.
- **Stand in v1:** achter het beleid `projectlog`, beginwaarde `schaduw` (`migraties/1358-mail-projectlog.sql:33`). In de schaduw alleen een rij in `mail_projectlog`; met `aan` ook de regel (`mail/projectlog-regel.mjs:19-20`, `mail/projectlog-regel.mjs:45-50`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde. De regel staat op naam van de eerste editor van de mailbox met een gebruiker (`mail/projectlog-regel.mjs:26-27`). Alleen de eigenaar ziet de regel (`alleen_eigenaar = true`, `mail/projectlog-regel.mjs:55`, `werk/projectlog.mjs:32`).
- **Schermen:** het projectlog in Projecten, met het label Vanzelf uit de mail · alleen jij (`werk/scherm.js:2330-2334`).
- **Routes, functie of taak:** de taak `mail-projectlog` met interval `10 * 60e3` (`server.mjs:1879-1883`); `projectlogRonde` (`mail/projectlog-regel.mjs:18-65`); `regelTekst` (`mail/projectlog-regel.mjs:12-16`).
- **Regels:**
  - Alleen berichten in een gewone mailbox, met een weging die niet privé en niet spam is, inkomend of uitgaand, niet verwijderd, niet in spam, prullenbak of concepten, ontvangen vanaf 14 dagen voor het koppelen; hooguit 200 per ronde (`mail/projectlog-regel.mjs:18`, `mail/projectlog-regel.mjs:22-35`).
  - Met `aan` komen ook berichten mee die in de schaduw al gezien zijn (`mail/projectlog-regel.mjs:21`, `mail/projectlog-regel.mjs:34`).
  - Een onderwerp dat privé lijkt, geen editor met gebruiker of een gespreks-id dat niet op Gmail lijkt: rij `ongedaan`, nooit een regel (`mail/projectlog-regel.mjs:8`, `mail/projectlog-regel.mjs:39-44`).
  - De regel: soort `mail`, bron `mailregel`, `extern_id` het bericht-id, datum in Amsterdam; idempotent op bron en `extern_id`; nooit voor een bericht dat al `geschreven` of `ongedaan` is (`mail/projectlog-regel.mjs:54-61`, `migraties/1192-projectlog.sql:25`).
  - Het onderwerp wordt ingekort tot 300 tekens; leeg wordt "(geen onderwerp)" (`mail/projectlog-regel.mjs:14`).
  - In het log alleen tellingen (`server.mjs:1881`).
- **Gegevens:** schrijft `project_log`, `mail_projectlog`; leest `mail_actie_beleid`, `mail_thread_projects`, `mail_threads`, `mailboxes`, `mail_weging`, `mail_messages`, `mailbox_grants`, `app_users`.
- **Toets:** `mail/toets.mjs:3656-3687` (schaduw, aan, geen tweede keer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectlogRonde`, `regelTekst` | `mail/projectlog-regel.mjs:18`, `mail/projectlog-regel.mjs:12` |
| De taak `mail-projectlog` | `server.mjs:1879` |
