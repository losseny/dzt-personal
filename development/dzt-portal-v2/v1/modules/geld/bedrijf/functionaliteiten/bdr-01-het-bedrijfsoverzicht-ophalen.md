# BDR-01 Het bedrijfsoverzicht ophalen

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server geeft alle gegevens van het bedrijf in vaste rubrieken terug, elk gegeven met label, waarde, een eventuele notitie en zijn bron, plus de lijst van wat nog niet is vastgelegd.
- **Stand in v1:** aan; niet achter een flag (`bedrijf/bedrijf.mjs:91-97`, `server.mjs:943`).
- **Wie:** alleen de eigenaar; zie [BDR-02](bdr-02-alleen-de-eigenaar-ook-op-het-portaal.md).
- **Schermen:** het scherm Bedrijf in Sales ([BDR-10](bdr-10-het-scherm-bedrijf-in-sales.md)).
- **Routes, functie of taak:** `GET /api/bedrijf` (`bedrijf/bedrijf.mjs:91`); opgenomen in de routes van de server op `server.mjs:943`, geïmporteerd op `server.mjs:158`.
- **Regels:**
  - Eerst de rijen uit Beheer (`uitBeheer`), daarna de rijen uit `bedrijf_gegeven` gesorteerd op `volgorde` en `id` (`bedrijf/bedrijf.mjs:93-95`).
  - De rijen worden verdeeld over acht rubrieken in een vaste volgorde: Registratie, Adres, Contact, Bank, Contracten, Adviseurs, Leveranciers en partners, Overig (`bedrijf/bedrijf.mjs:86-87`). Een rubriek zonder rijen valt weg (`bedrijf/bedrijf.mjs:96`).
  - Per rij uit het archief gaan `rubriek`, `label`, `waarde`, `notitie`, `bron_titel` en `bron_datum` mee; `bron_id` gaat niet mee (`bedrijf/bedrijf.mjs:94`).
  - Een rij uit Beheer heeft als bron de vaste tekst `BEHEER` en geen datum of notitie (`bedrijf/bedrijf.mjs:9`, `bedrijf/bedrijf.mjs:80`).
  - Het antwoord bevat ook `leeg`: de vaste lijst uit [BDR-09](bdr-09-wat-nog-niet-is-vastgelegd.md) (`bedrijf/bedrijf.mjs:96`).
  - Ontbreekt de instelling `bedrijf`, dan rekent de route met een leeg object (`bedrijf/bedrijf.mjs:93`).
  - Geen audit, geen schrijfactie (`bedrijf/bedrijf.mjs:91-97`).
- **Gegevens:** leest `instelling` (sleutel `bedrijf`) en `bedrijf_gegeven`.
- **Toets:** `bedrijf/toets.mjs:82-91` (rubrieken in volgorde, bron bij elk gegeven, IBAN uit Beheer, `leeg`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakBedrijfRoutes` | `bedrijf/bedrijf.mjs:89` |
| `GET /api/bedrijf` | `bedrijf/bedrijf.mjs:91-97` |
| `RUBRIEKEN` | `bedrijf/bedrijf.mjs:86-87` |
| opname in de server | `server.mjs:158`, `server.mjs:943` |
