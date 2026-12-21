# MLN-15 Bijlagen van gekoppelde mail naar Drive en Documenten

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** echte bijlagen (tekeningen, pdf, Office, zip) uit gesprekken die aan een project hangen, gaan als kopie naar een eigen map in Drive en komen bij de Documenten van het project. Het team ziet het document, niet de mail.
- **Stand in v1:** achter het beleid `projectbijlage`, beginwaarde `schaduw` (`migraties/1359-project-alias-doc-geinstalleerd.sql:28`). In de schaduw alleen een rij in `mail_projectbijlage`; met `aan` ook de kopie (`mail/projectbijlage.mjs:26-27`, `mail/projectbijlage.mjs:52`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde. De bijlage wordt gelezen met de account die de mailbox verbond; het document staat op naam van zijn gebruiker (`mail/projectbijlage.mjs:30`, `mail/projectbijlage.mjs:38-39`, `mail/projectbijlage.mjs:55`, `mail/projectbijlage.mjs:65`).
- **Schermen:** geen eigen scherm; het document staat bij de Documenten van het project (module van de projectdocumenten).
- **Routes, functie of taak:** de taak `mail-projectbijlage` met interval `10 * 60e3` (`server.mjs:1889-1894`); `bijlageRonde` (`mail/projectbijlage.mjs:25-77`); `bijlageKeuze` (`mail/projectbijlage.mjs:15-19`).
- **Regels:**
  - Alleen berichten in een gewone mailbox, weging niet privé en niet spam, inkomend of uitgaand, niet in spam, prullenbak of concepten, vanaf 14 dagen voor het koppelen; een bijlage die geen plaatje is en volgens de metadata hooguit 25 MB (`mail/projectbijlage.mjs:10`, `mail/projectbijlage.mjs:28-42`).
  - Per ronde hooguit vijf kopieën; de vraag leest hooguit twintig rijen (`mail/projectbijlage.mjs:25`, `mail/projectbijlage.mjs:42`, `mail/projectbijlage.mjs:49`).
  - Een onderwerp dat privé lijkt of geen verbonden mailbox: `overgeslagen` (`mail/projectbijlage.mjs:51`).
  - De soort wordt gekeurd na het ophalen: alleen pdf, dwg, dxf, xlsx, xls, docx, doc en zip; dwg en dxf worden soort `tekening`; groter dan 25 MB: `overgeslagen` (`mail/projectbijlage.mjs:9`, `mail/projectbijlage.mjs:15-19`, `mail/projectbijlage.mjs:56-57`).
  - De kopie gaat naar de map "DZT Projectmail" en daarin een map met de projectnaam en het id (`mail/projectbijlage.mjs:11`, `mail/projectbijlage.mjs:58-61`).
  - Het document: bron `mailbijlage`, `extern_id` bericht en deel, de Drive-link, `herkomst` met afzender en datum (`mail/projectbijlage.mjs:63-66`, `migraties/1359-project-alias-doc-geinstalleerd.sql:17`). Een kopie in DZT zelf haalt een andere ronde later op (`mail/projectbijlage.mjs:62`).
  - Een fout: stand `fout`, geen nieuwe poging vanzelf; in het log alleen de code (`mail/projectbijlage.mjs:69-74`).
  - Eén keer per bijlage: de sleutel is bericht en deel; een rij wordt alleen overschreven vanaf `schaduw` (`mail/projectbijlage.mjs:44-46`, `migraties/1359-project-alias-doc-geinstalleerd.sql:25`).
- **Gegevens:** schrijft `mail_projectbijlage`, `documenten`; leest `mail_actie_beleid`, `mail_thread_projects`, `mail_threads`, `project`, `mailboxes`, `mail_weging`, `mail_messages`, `gmail_connections`, `app_users`.
- **Toets:** `mail/toets.mjs:3711-3728`.
- **Zekerheid:** `[gecontroleerd]`. De Drive-functies (`drive.mjs`) en `gmail.bijlage` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bijlageRonde`, `bijlageKeuze` | `mail/projectbijlage.mjs:25`, `mail/projectbijlage.mjs:15` |
| De taak `mail-projectbijlage` | `server.mjs:1889` |
