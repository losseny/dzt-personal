# OFF-13 Hoofdstukken en optietabel

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vrije hoofdstukken vóór of na de prijstabel, met een eenvoudige opmaak in platte tekst (tussenkop, info- en let-op-blok,
  genummerde punten en bolletjes, een prijstabel, beelden uit de tekeningen, vet) en per hoofdstuk een optietabel met hooguit één aanbevolen
  kolom. Een knop zet het vaste blok Care-niveaus erin met de zin over reactietijden in de opmerkingen.
- **Stand in v1:** aan (`offerte-hoofdstuk.mjs`, `sales.mjs:1022`, `sales.mjs:115-117`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (via `PUT /api/offertes/:id`, OFF-12).
- **Schermen:** blok Hoofdstukken in `toonOfferte` met `tekenHfd` en `tabelEditor` (`sales/schermen.js:777-826`).
- **Routes, functie of taak:** `PUT /api/offertes/:id` met `hoofdstukken` (`sales.mjs:1022`); `keurHoofdstukken`
  (`offerte-hoofdstuk.mjs:20-42`), `hoofdstukHtml` (`offerte-hoofdstuk.mjs:89-118`), `hoofdstukSecties` (`offerte-hoofdstuk.mjs:121-125`).
- **Regels:** hooguit acht hoofdstukken; titel tot 120, plek `voor` of `na`, tekst tot 12.000 tekens (`offerte-hoofdstuk.mjs:21-26`). Een tabel
  heeft 2 tot 6 kolommen, 1 tot 15 rijen, hooguit één aanbevolen kolom, cellen tot 400 tekens (`offerte-hoofdstuk.mjs:30-37`). Alle invoer
  wordt eerst ge-escaped (`offerte-hoofdstuk.mjs:10`, `offerte-hoofdstuk.mjs:13-16`). Tussen € en het bedrag komt een vaste spatie, zodat de
  controle van de kit het bedrag terugleest (`offerte-hoofdstuk.mjs:14-15`). Wat `[beeld 1 2]` plaatst, komt niet nog eens onder Tekeningen
  (`offerte-hoofdstuk.mjs:75-77`, `sales.mjs:115-117`). Met hoofdstukken telt de PDF als lang (tot tien pagina's, OFF-15,
  `sales.mjs:140`). De vaste tekst van de Care-niveaus en de reactietijden staat in de schermcode (`sales/schermen.js:59-82`,
  `sales/schermen.js:815-821`). In de hash van de vaste versie gaan hoofdstukken alleen mee als ze er zijn (`sales.mjs:184`).
- **Gegevens:** `offerte.hoofdstukken` (`migraties/1294-offerte-hoofdstukken.sql:5`).
- **Toets:** `toets-offerteimport.mjs:407` en `toets-offerteimport.mjs:453` (hoofdstukken, raming, prijstabel en beelden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurHoofdstukken`, `hoofdstukHtml`, `tabelHtml`, `beeldNrs` | `offerte-hoofdstuk.mjs:20`, `offerte-hoofdstuk.mjs:89`, `offerte-hoofdstuk.mjs:68`, `offerte-hoofdstuk.mjs:76` |
| `CARE_NIVEAUS`, `CARE_REACTIETIJD`, `tekenHfd` | `sales/schermen.js:67`, `sales/schermen.js:61`, `sales/schermen.js:802` |
