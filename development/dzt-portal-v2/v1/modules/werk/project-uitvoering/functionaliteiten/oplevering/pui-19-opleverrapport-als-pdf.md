# PUI-19 Het opleverrapport als PDF

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de collega opent het opleverrapport als PDF: voor het tekenen een voorbeeld van nu, daarna het bewaarde document uit Reports.
- **Stand in v1:** per project en achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`oplevering/oplevering.mjs:312`).
- **Schermen:** knop Rapport (PDF) op `/oplevering`; na vastleggen Getekend rapport (PDF) of Rapport (PDF) (`oplevering/scherm.js:163`, `oplevering/scherm.js:125`).
- **Routes, functie of taak:** `GET /api/oplevering/:id/pdf` (`oplevering/oplevering.mjs:311-315`); `opleverPdf` (`oplevering/oplevering.mjs:232-235`), `vastRapport` (`oplevering/oplevering.mjs:179-190`), `rapportHtml` (`oplevering/oplevering.mjs:110-145`).
- **Regels:**
  - Na vastleggen het document uit `klant_document`; is dat er niet meer, dan opnieuw uit de `snapshot` met de handtekening en het akkoord (`oplevering/oplevering.mjs:313-314`, `oplevering/oplevering.mjs:234`).
  - Voor vastleggen een voorbeeld met de punten van nu, met de melding Voorbeeld; het wordt niet bewaard (`oplevering/oplevering.mjs:233`, `oplevering/oplevering.mjs:141`).
  - Het rapport: tellers, samenvatting met restpunten (Niet goed), de aftekenlijst per groep, extra werk, opmerkingen, de ondertekening of de afronding; op een nieuwe pagina het installatiedeel als de documentatie een apparaat heeft (`oplevering/oplevering.mjs:110-145`, `oplevering/oplevering.mjs:227`).
  - Alleen de punten die meegaan; nooit een bedrag, een interne notitie, een login of een wachtwoord (commentaar `oplevering/oplevering.mjs:103-109`); de plekken gaan er niet in (`oplevering/oplevering.mjs:183`, `oplevering/oplevering.mjs:227`).
  - De bestandsnaam is `opleverrapport-<project>.pdf` met alleen letters en cijfers (`oplevering/oplevering.mjs:297`).
- **Gegevens:** leest `oplevering`, `klant_document`, `oplevering_akkoord` en de bronnen van PUI-12; de documentatie via `installatieVan`.
- **Toets:** `oplevering/toets.mjs:59`, `oplevering/toets.mjs:238`.
- **Zekerheid:** `[gecontroleerd]`; `installatieVan` en `documentHtml` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/oplevering/:id/pdf'`, `opleverPdf`, `vastRapport`, `rapportHtml` | `oplevering/oplevering.mjs:311`, `oplevering/oplevering.mjs:232`, `oplevering/oplevering.mjs:179`, `oplevering/oplevering.mjs:110` |
