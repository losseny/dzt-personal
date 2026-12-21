# SVC-29 Mail wordt ticket: de intake

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke minuut leest de ronde de nieuwe berichten uit de supportmailbox. Een nieuw gesprek wordt één ticket in Triage; een volgend bericht komt bij het bestaande ticket in het werklog; ruis, storingen en Care-meldingen worden geen ticket. Een regel, geen AI.
- **Stand in v1:** schaduw: `werk.intake` begint false en `werk.intake.schaduw` true (`migraties/1127-werk-intake.sql:42-45`). In de schaduw legt hij per bericht alleen vast wat hij zou doen (`werk/support.mjs:209-230`). Alleen na de overstap (`werk/support.mjs:193`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde.
- **Schermen:** geen eigen scherm; de uitkomst staat in SVC-33 en de tickets in Tickets.
- **Routes, functie of taak:** taak `werk-intake`, elke `60e3` ms (`server.mjs:2203-2207`); `intakeRonde` (`werk/support.mjs:192-236`), `besluit` (`werk/support.mjs:148-170`), `nieuwBericht` (`werk/support.mjs:177-185`), `ticketUit` (`werk/support.mjs:130-142`).
- **Regels:** alleen berichten vanaf `mailboxes.inname_vanaf`, nooit spam, prullenbak of concept, hooguit 100 per ronde, elk één keer (`werk/support.mjs:197-199`, `werk/support.mjs:209`). Eerst het gekoppelde gesprek, dan `[SER-n]` in het onderwerp; nooit op alleen het onderwerp (`werk/support.mjs:144-154`). Een sleutel in het onderwerp telt alleen als de afzender al in een gekoppeld gesprek schreef of bij de klant van het ticket hoort (`werk/support.mjs:155-162`). Richting uit = label SENT of een afzender op het eigen domein, behalve het groepsadres, de supportmailbox zelf en de systeemafzender van Neryx (`werk/support.mjs:48-64`; adressen niet overgenomen). Een eerste bericht van DZT maakt geen ticket (`werk/support.mjs:168`). Een nieuw ticket: titel = onderwerp zonder "[Support | DZT]", omschrijving = afzender plus tekst tot 8000 tekens, bron `mail`, `bron_ref` = het Gmail-gesprek (`werk/support.mjs:112`, `werk/support.mjs:133-134`). De klant alleen als het zeker is: een domein bij precies één klant, freemail alleen op het hele adres (`werk/support.mjs:116-121`). Een vervolgbericht wordt `mail_in` of `mail_uit`, tekst tot 4000 tekens (`werk/support.mjs:222-226`). Een fout bij één bericht stopt de rest niet (`werk/support.mjs:233`).
- **Gegevens:** leest `support_bericht`, `mailboxes`, `werk_mail`, `werk_alias`; schrijft `werk_mail_in`, `werk_mail`, `werkitem`, `werkbericht`, `werk_ruis`, `audit_event`.
- **Toets:** `werk/toets-a.mjs` (schaduw, aan, ruis, vervolg, [SER-…], heropenen, Toch ticket, brug stopt).
- **Zekerheid:** `[gecontroleerd]`; de Gmail-sync die `support_bericht` vult, is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `intakeRonde`, `besluit`, `nieuwBericht`, `ticketUit` | `werk/support.mjs:192`, `werk/support.mjs:148`, `werk/support.mjs:177`, `werk/support.mjs:130` |
| `richtingVan`, `titelVan`, `sleutelIn`, `klantVan` | `werk/support.mjs:57`, `werk/support.mjs:112`, `werk/support.mjs:114`, `werk/support.mjs:117` |
| taak | `server.mjs:2203` |
