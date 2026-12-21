# MLN-08 De koppelregel: een gesprek vanzelf aan een project hangen

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een vaste regel (geen AI) bekijkt zakelijke gesprekken zonder koppeling en vindt het project. Zeker = vanzelf koppelen; twijfel = een vraag met kandidaten; anders niets.
- **Stand in v1:** achter het beleid `koppelregel` in `mail_actie_beleid`, beginwaarde `schaduw` (`migraties/1345-mail-koppelregel.sql:22`). In de schaduw legt de regel alleen vast in `mail_koppelregel`; koppelen gebeurt alleen met `aan` (`mail/koppelregel.mjs:116-117`, `mail/koppelregel.mjs:148`). Zonder de flag `crm.postgres` (beginwaarde false, `migraties/1216-crm.sql:21`) draait de ronde niet (`mail/koppelregel.mjs:132-133`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde. De koppeling krijgt als `linked_by` de eerste editor van de mailbox (`mail/koppelregel.mjs:122`, `mail/koppelregel.mjs:150-152`).
- **Schermen:** geen scherm voor de ronde; de uitkomst toont het gespreksblad (MLN-09).
- **Routes, functie of taak:** de taak `mail-koppelregel` met interval `10 * 60e3` (`server.mjs:1873-1877`); `koppelRonde` (`mail/koppelregel.mjs:115-156`); `kies` (`mail/koppelregel.mjs:37-67`); `context` (`mail/koppelregel.mjs:83-109`); `naamKern` (`mail/koppelregel.mjs:19-22`).
- **Regels:**
  - Welke gesprekken: in een gewone mailbox, met een weging, zonder koppeling in `mail_thread_projects`, nog niet bekeken of in de schaduw bekeken op een oudere versie, met een bericht van de laatste 60 dagen (niet verwijderd, niet spam of prullenbak); hooguit 300 per ronde (`mail/koppelregel.mjs:115`, `mail/koppelregel.mjs:118-130`).
  - Privé, bak `spam` of een onderwerp dat volgens `lijktPrive` privé lijkt: uitkomst `niets` met reden `prive_of_spam`, maar wel een rij, zodat het gesprek niet elke ronde terugkomt (`mail/koppelregel.mjs:138-143`).
  - `kies`, op volgorde: een offertenummer `of-` met vier of meer cijfers in het onderwerp; een PO-bericht bij een offerte; een projectcode (vier of meer tekens) als los woord; een vaste alias van het project als los woord; de kern van de projectnaam als los woord; een offerte, inkoopfactuur, regel in het projectlog, ticket of Linear-issue waar het gesprek al aan hangt; de klant uit de adressen met precies één lopend project (`mail/koppelregel.mjs:37-67`).
  - Bij meer treffers op alias, naam, eerdere koppeling, klant of klanten: `vraag` met hooguit zes kandidaten (`mail/koppelregel.mjs:11`, `mail/koppelregel.mjs:48`, `mail/koppelregel.mjs:51`, `mail/koppelregel.mjs:54`, `mail/koppelregel.mjs:59`, `mail/koppelregel.mjs:62-64`).
  - De kern van een projectnaam: zonder een voorvoegsel voor schepen, tot een haakje, middenpunt of streepje; telt alleen met minstens één woord van vijf tekens dat niet in de lijst `ALGEMEEN` staat (`mail/koppelregel.mjs:15-22`).
  - Alleen lopende projecten (actief, niet afgerond) tellen (`mail/koppelregel.mjs:86-88`, `mail/koppelregel.mjs:104-107`).
  - De rij in `mail_koppelregel` wordt alleen overschreven zolang hij op `schaduw` staat (`mail/koppelregel.mjs:144-147`).
  - Koppelen met `aan`, uitkomst `zeker` en een eigenaar: in één stap, met `bron = 'regel'`; staat er intussen een koppeling, dan niets (`mail/koppelregel.mjs:148-153`, `migraties/1345-mail-koppelregel.sql:5`).
  - In het log alleen tellingen (`server.mjs:1875`).
- **Gegevens:** schrijft `mail_koppelregel`, `mail_thread_projects`; leest `mail_actie_beleid`, `mail_threads`, `mailboxes`, `mail_weging`, `mail_messages`, `mailbox_grants`, `project`, `offerte`, `inkoopfactuur`, `project_log`, `werk_mail`, `werkitem`, `mail_thread_linear`, `po_order`, `externe_ref` en de klanten via `leesNotionBron` (`mail/koppelregel.mjs:70-80`).
- **Toets:** `mail/koppelregel-toets.mjs:9-38` (de keuze van `kies` en `naamKern`; geladen door `mail/toets.mjs:9`); `mail/toets.mjs:3633-3637` (de ronde in de schaduw).
- **Zekerheid:** `[gecontroleerd]` voor de regel; `crmAan`, `klantVanAdres` en `leesNotionBron` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppelRonde`, `kies`, `context`, `naamKern` | `mail/koppelregel.mjs:115`, `mail/koppelregel.mjs:37`, `mail/koppelregel.mjs:83`, `mail/koppelregel.mjs:19` |
| De taak `mail-koppelregel` | `server.mjs:1873` |
