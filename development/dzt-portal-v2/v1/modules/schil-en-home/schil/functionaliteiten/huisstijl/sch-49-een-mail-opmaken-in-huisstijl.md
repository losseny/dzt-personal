# SCH-49 Een mail opmaken in huisstijl

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de aanvrager levert onderwerp, kicker, kop en blokken; de server geeft de mail terug als HTML en als platte tekst. Er wordt niets verstuurd en niets bewaard.
- **Stand in v1:** de route zelf heeft geen flag (`huisstijl/routes.mjs:154`); de MCP-tool `mail_opmaken` staat achter `uren.mcp` en `mcp.stijl` (beginwaarde `false`, `migraties/1340-mcp-stijl.sql:37`; `urenmcp/mcp.mjs:1046-1047`). `[gecontroleerd]`.
- **Wie:** de eigen kring: geen agent-account en niet de rol agent, finance, partner, marketing, klant of kantoorscherm (`huisstijl/routes.mjs:69`, `hulp.mjs:13-14`); een ander krijgt 404.
- **Schermen:** geen scherm; alleen de API en de MCP-tool `mail_opmaken` (`urenmcp/mcp.mjs:1512`).
- **Routes, functie of taak:** `POST /api/stijlmail` met `mail` en `klant_id` (`huisstijl/routes.mjs:154-164`). `keurMail`, `alsDocument`, `mailHtml`, `mailTekst` (`huisstijl/mail.mjs:27`, `huisstijl/mail.mjs:49`, `huisstijl/mail.mjs:52`, `huisstijl/mail.mjs:74`).
- **Regels:** vorm: onderwerp 3 tot 150 tekens, kicker ten hoogste 40, kop 3 tot 120, lezer intern, klant of derde, 1 tot 40 blokken; een blok is precies één van `p`, `h`, `ul` (1 tot 8 punten) of `kaart` met 1 tot 6 regels (`huisstijl/mail.mjs:30-43`). De lezer `klant` eist een klant (`huisstijl/routes.mjs:160`). De inhoud gaat door dezelfde keuring als een document (`huisstijl/routes.mjs:161`; SCH-44). De HTML is één tabel van ten hoogste 600 px met inline stijlen, een kop met het witte logo en een voettekst met een vast e-mailadres en webadres (`huisstijl/mail.mjs:55-71`; adres niet overgenomen). `merk` en `onder` in het verzoek vervangen de naam in de kop en zetten er een tweede tekst achter; ze worden niet gekeurd op vorm (`huisstijl/mail.mjs:60-61`). De platte tekst laat de sterretjes van vet weg (`huisstijl/mail.mjs:82`). De route schrijft niets, ook geen audit (`huisstijl/routes.mjs:154-164`). De vier blokken moeten letterlijk gelijk zijn aan die in het sjabloon `huisstijl/mail-maak.mjs.txt`; de toets bewaakt dat (`huisstijl/mail.mjs:6`). Op de host van het portaal staat dit pad niet in `PORTAAL_PAD` (`server.mjs:267`).
- **Gegevens:** leest `klant` en `product_prijs` voor de keuring; schrijft niets.
- **Toets:** `huisstijl/toets.mjs:22` (de blokken tegen het sjabloon) en `huisstijl/toets.mjs:152` (de tool; een mail bewaart niets).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/stijlmail'` | `huisstijl/routes.mjs:154` |
| `keurMail` | `huisstijl/mail.mjs:27` |
| `mailHtml`, `mailTekst` | `huisstijl/mail.mjs:52`, `huisstijl/mail.mjs:74` |
| `P`, `UL`, `H2`, `KAART` | `huisstijl/mail.mjs:18-24` |
| `mailOpmaken` | `urenmcp/mcp.mjs:1046` |
