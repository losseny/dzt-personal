# MLW-42 Samenvatting per mail

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor elk nieuw inkomend bericht in Gevraagd aan mij en Meelezen komt er vanzelf een korte samenvatting van hooguit twee zinnen. Een kort bericht toont zijn eigen tekst zonder model; lange berichten gaan gebundeld naar het model. Alleen leestekst in DZT; er verandert of vertrekt niets.
- **Stand in v1:** achter de flag `mail.samenvatting` (beginwaarde false, `migraties/1361-mail-samenvatting.sql:14`; `mail/samenvatting.mjs:78`). De regel voor korte berichten en het bundelen achter `mail.samenvatting.kort` (beginwaarde true, `migraties/1577-mail-zuinig.sql:8`; `mail/samenvatting.mjs:80`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** de samenvatting staat in de lijst en het gesprek van mail-kern (`mail/routes.mjs:183`, `mail/routes.mjs:346`).
- **Routes, functie of taak:** de taak `mail-samenvatting` elke 2 minuten, soort `ai` (`server.mjs:1887`, `achtergrond.mjs:39-45`); `samenvatRonde` (`mail/samenvatting.mjs:77-139`), `samenvatPrompt` (`mail/samenvatting.mjs:27-37`), `bundelPrompt` (`mail/samenvatting.mjs:40-47`), `keurBundel` (`mail/samenvatting.mjs:50-59`), `keurSamenvatting` (`mail/samenvatting.mjs:71-75`), `eersteZin` (`mail/samenvatting.mjs:64-68`).
- **Regels:**
  - Alleen inkomende berichten van de laatste drie dagen in een gewone mailbox, met bak todo of info in het filter, niet in Spam of Prullenbak, niet door de gebruiker op spam gezet, met een niet-privé weging (`mail/samenvatting.mjs:85-95`). Een gesprek zonder weging valt eruit (`mail/samenvatting.mjs:90`).
  - Alleen de eigen platte tekst van dat bericht, hooguit 6000 tekens; privé volgens de vaste toets of minder dan vijf tekens: `overgeslagen` (`mail/samenvatting.mjs:101-102`).
  - Hooguit `DAG_MAX` (300) per dag naar het model; een korte tekst telt niet mee; standaard hooguit 16 per ronde (`mail/samenvatting.mjs:22`, `mail/samenvatting.mjs:77`, `mail/samenvatting.mjs:82-84`).
  - Met `mail.samenvatting.kort`: hooguit `KORT` (400) tekens is de tekst zelf, bron `regel` (`mail/samenvatting.mjs:103-105`); lange berichten per `PER_AANROEP` (8) in één aanroep, pas als er acht klaarstaan of de oudste `WACHT` (10 minuten) binnen is (`mail/samenvatting.mjs:117-119`); nog één poging voor wat ontbreekt, daarna de eerste zin, bron `terugval` (`mail/samenvatting.mjs:122-136`); is het model weg, dan een half uur meteen de eerste zin (`mail/samenvatting.mjs:24`, `mail/samenvatting.mjs:131`).
  - Zonder die flag: per bericht één aanroep; login of limiet stopt de ronde zonder iets vast te leggen (`mail/samenvatting.mjs:107-115`).
  - Keuring: 10 tot 400 tekens, geen link, www of e-mailadres (`mail/samenvatting.mjs:71-75`).
  - Eén rij per bericht, ook bij een fout: nooit opnieuw (`mail/samenvatting.mjs:7`, `mail/samenvatting.mjs:97-98`). Het model is Haiku met 3 minuten (`mail/samenvatting.mjs:77`). In het log alleen tellingen (`server.mjs:1887`).
- **Gegevens:** schrijft `mail_samenvatting` (`migraties/1361-mail-samenvatting.sql:5-13`, `migraties/1577-mail-zuinig.sql:7`); leest `mail_messages`, `mail_threads`, `mailboxes`, `mail_filter`, `mail_weging`, `mail_bak`.
- **Toets:** `mail/toets.mjs:3790-3881`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `samenvatRonde`, `keurBundel`, `eersteZin`, de taak | `mail/samenvatting.mjs:77`, `mail/samenvatting.mjs:50`, `mail/samenvatting.mjs:64`, `server.mjs:1887` |
