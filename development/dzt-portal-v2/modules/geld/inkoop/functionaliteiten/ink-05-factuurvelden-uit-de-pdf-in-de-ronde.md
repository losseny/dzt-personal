# INK-05 Factuurvelden uit de PDF lezen in de ronde

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na het label leest de ronde de PDF van open facturen die nog niet gelezen zijn, vers uit Gmail. Een vaste regel (geen AI) vult daarna
  factuurnummer, datums, bedrag, IBAN, tenaamstelling, kenmerk, betaalwijze, entiteit en creditnota in. De PDF wordt niet
  bewaard.
- **Stand in v1:** onderdeel van de labelronde, dus achter de sleutel `inkoopfactuur` (INK-02); alleen als de Gmail-koppeling
  `pdfDelen` heeft (`inkoop/inkoop.mjs:165`).
- **Wie:** geen gebruiker; de taak `inkoop-label` of Nu verversen.
- **Schermen:** geen eigen scherm; de velden en de meldingen staan in het overzicht (INK-07, INK-08).
- **Routes, functie of taak:** `labelRonde` (`inkoop/inkoop.mjs:164-175`); `vulUitPdf` (`inkoop/inkoop.mjs:186-214`); `leesFactuur`
  (`inkoop/pdf.mjs:77-126`).
- **Regels:**
  - Hooguit 30 rijen per ronde: met een Gmail-bericht, nog niet gelezen, niet betaald, niet in de schaduw (`inkoop/inkoop.mjs:166-167`).
  - Per bericht hooguit drie PDF-delen, elk tot 10 MB; het eerste deel met een bedrag of met `geen_factuur` wint
    (`inkoop/inkoop.mjs:194-202`). De tekst komt van `pdfTekst` uit `po/po.mjs` (`inkoop/inkoop.mjs:187`).
  - Alleen lege velden worden gevuld (`coalesce`); entiteit en creditnota alleen bij de eerste keer lezen; de status verandert nooit
    (`inkoop/inkoop.mjs:205-210`).
  - De uitkomst staat in `pdf_code`: `ok`, `deels:<wat mist>`, `geen_pdf` of `geen_tekst`; een fout in de ronde telt als `fout` en
    het log krijgt alleen het id en een code (`inkoop/inkoop.mjs:169-173`, `inkoop/inkoop.mjs:203`).
  - De regels van `leesFactuur`:
    - Een rekeningoverzicht, aanmaning of betalingsherinnering geeft alleen `betaalwijze` `geen_factuur` (`inkoop/pdf.mjs:80-82`).
    - Factuurnummer uit het onderwerp als het ook in de PDF staat, anders naast een label in de PDF; een datum of jaartal is nooit
      een nummer (`inkoop/pdf.mjs:71-72`, `inkoop/pdf.mjs:86-90`).
    - Bedrag: het drietal excl., btw en totaal waarbij btw 21% of 9% is, met één cent speling; het grootste totaal wint; negatief is
      een creditnota (`inkoop/pdf.mjs:29-43`, `inkoop/pdf.mjs:92-94`).
    - Factuurdatum naast het label, anders via "binnen N dagen", anders de laatste datum tot de ontvangstdag en hooguit 60 dagen
      ervoor; vervaldatum is factuurdatum plus N, of de enige latere datum tot 120 dagen bij "Vervaldatum" (`inkoop/pdf.mjs:97-104`).
    - IBAN: precies één geldig IBAN (mod 97, lengte per land) dat niet een eigen IBAN is; meer geeft `meer_ibans`
      (`inkoop/pdf.mjs:55-68`, `inkoop/pdf.mjs:106-109`).
    - Tenaamstelling uit "t.n.v." of "in the name of", anders een vaste naam per afzenderdomein uit `LEVERANCIER`
      (`inkoop/pdf.mjs:9-14`, `inkoop/pdf.mjs:114`; namen niet overgenomen).
    - Betaalwijze `incasso`, `creditcard` of, met een IBAN, `overboeking` (`inkoop/pdf.mjs:116-118`).
    - Entiteit uit de naam van een van de twee eigen bedrijven in de tekst, anders `geadresseerd` in `mist`
      (`inkoop/pdf.mjs:120-122`).
- **Gegevens:** leest `inkoopfactuur`, `instelling` (`inkoop_betalen`, `bedrijf`); schrijft `inkoopfactuur`.
- **Toets:** `inkoop/toets.mjs:64-115` (PDF-regels), `inkoop/toets.mjs:368-387` (in de ronde).
- **Zekerheid:** `[gecontroleerd]`. Hoe `pdfTekst` de tekst maakt, is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| PDF-deel van de ronde | `inkoop/inkoop.mjs:164` |
| `vulUitPdf` | `inkoop/inkoop.mjs:186` |
| `leesFactuur`, `totaal`, `datums`, `ibans` | `inkoop/pdf.mjs:77`, `inkoop/pdf.mjs:29`, `inkoop/pdf.mjs:46`, `inkoop/pdf.mjs:56` |
| `pdfDelen` | `gmail.mjs:219` |
