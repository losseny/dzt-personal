# VSL-04 Het verslag op de klantkaart

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een Wispr-meeting bij een klant maakt het systeem een verslag in huisstijl: een PDF met daarnaast de HTML waar de PDF uit komt, als document van soort rapport op de klantkaart, bij het project als dat er is. Geen AI: de tekst komt alleen uit de samenvatting van Wispr (`verslag/verslag.mjs:6-10`).
- **Stand in v1:** flag `verslag`, beginwaarde true (`migraties/1056-verslag.sql:25-27`, `verslag/verslag.mjs:234`). Meetings die er vóór migratie 1056 al waren, staan op `nvt` en krijgen geen verslag (`migraties/1056-verslag.sql:15-16`). `[gecontroleerd]`.
- **Wie:** het systeem op naam van de eigenaar (`gemaakt_door`, `verslag/verslag.mjs:159-161`); alleen notities die de eigenaar zelf maakte (`verslag/verslag.mjs:238`).
- **Schermen:** geen eigen scherm. Het document staat op de klantkaart en in My DZT (modules `klanten` en `klantportaal`; niet gelezen).
- **Routes, functie of taak:** taak `verslag` (VSL-07); `samenvatting` (`verslag/verslag.mjs:42-56`), `verslagHtml` (`verslag/verslag.mjs:96-134`), `verslagEnTaken` (`verslag/verslag.mjs:154-186`), `maakPdf` uit `factuur_pdf.mjs:125` (`server.mjs:2340`).
- **Regels:**
  - De samenvatting is alles vóór "Eigen notities" en vóór de voetregel "_Uit Wispr Flow"; vet wordt platte tekst; regels onder een kop die op actiepunten lijkt (`ACTIEKOP`: volgende stappen, actiepunten, acties, action items, next steps, to-do) gaan niet in de tekst maar in de actietabel, als "- (wie) actie" (`verslag/verslag.mjs:36`, `verslag/verslag.mjs:43-55`).
  - Het verslag toont titel, datum (begin van de meeting, anders het moment van lezen), klant, project, deelnemers uit de agenda (VSL-06), de samenvatting en een tabel Actiepunten met nummers `A-01`, `A-02` en zo verder (`verslag/verslag.mjs:96-134`, `verslag/verslag.mjs:213`). Alle tekst wordt ge-escaped (`verslag/verslag.mjs:31`).
  - Huisstijl: het briefhoofd van de offerte met logo, lettertype Poppins uit `factuur_pdf.mjs` en de voetregel "vertrouwelijk" (`verslag/verslag.mjs:23`, `verslag/verslag.mjs:107-132`).
  - Het document gaat in `klant_document` met soort `rapport`, bron `verslag`, titel "Verslag <titel>" (hooguit 200 tekens), de datum van de meeting, de PDF met zijn SHA-256 en de HTML (`verslag/verslag.mjs:158-161`). Bestaat dezelfde PDF al bij die klant, dan komt er geen tweede (`ON CONFLICT (klant_id, pdf_sha256) DO NOTHING`, `verslag/verslag.mjs:160`).
  - Audit `document.opgeslagen` met klant, soort, bytes en bron (`verslag/verslag.mjs:162`).
  - Het document-id en het aantal taken gaan in `wispr_meeting` in dezelfde transactie als de taken (`verslag/verslag.mjs:182-183`). Is `taken` al gezet, dan maakt een herhaling geen tweede verslag (`verslag/verslag.mjs:222`).
  - Weghalen kan op de klantkaart (commentaar `verslag/verslag.mjs:9-10`; niet in deze module).
- **Gegevens:** schrijft `klant_document`, `wispr_meeting`, `audit_event`; leest `notitie`, `project`, `klant`.
- **Toets:** `verslag/toets.mjs:27-58` (de pure stukken), `verslag/toets.mjs:59-182` (de ronde).
- **Zekerheid:** `[gecontroleerd]`. Hoe de klantkaart het document toont of laat weghalen, is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `samenvatting`, `ACTIEKOP` | `verslag/verslag.mjs:42`, `verslag/verslag.mjs:36` |
| `verslagHtml` | `verslag/verslag.mjs:96` |
| `verslagEnTaken` (het document) | `verslag/verslag.mjs:154-162` |
| `maakVerslag` | `verslag/verslag.mjs:211` |
