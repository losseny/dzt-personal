# KPO-16 Maintenance: Care-contract, uren, servicebeurten en rapporten

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per Care-contract de looptijd, de support- en onderhoudsuren van de lopende periode naast de inbegrepen uren; de vaste techneut; de vaste servicebeurten met de vorige en de volgende datum; de Care-rapporten en health checks. De techneut van een lopend contract staat ook in Contact.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#maintenance` (`klantportaal/scherm.js:510-532`); Contact (`klantportaal/scherm.js:389-393`).
- **Routes, functie of taak:** `GET /api/mijn`, deel onderhoud (`klantportaal/routes.mjs:285-302`, `klantportaal/routes.mjs:371`); `huidigePeriode` (`klantportaal/routes.mjs:187-196`); `careUren` uit `care/rapport.mjs` (`klantportaal/routes.mjs:17`, `klantportaal/routes.mjs:294`); `volgendeVervaldag` uit `werk/kern.mjs` (`klantportaal/routes.mjs:19`, `klantportaal/routes.mjs:302`).
- **Regels:** de lopende periode volgt uit de startdatum in stappen van een maand, kwartaal of jaar; een start op de 29e tot en met de 31e klemt op de laatste dag van een kortere maand (`klantportaal/routes.mjs:182-196`). Uren alleen als totaal, nooit per persoon of als bedrag (`klantportaal/routes.mjs:285-286`). Het scherm rondt af op halve uren (`klantportaal/scherm.js:176`, `klantportaal/scherm.js:515`). De techneut alleen met voornaam en alleen als hij actief is (`klantportaal/routes.mjs:289-290`). Servicebeurten: actieve rijen van `werk_terugkerend`; de vorige is de laatste afgeronde werkitem met `klant_ziet` (`klantportaal/routes.mjs:298-302`). Rapporten: documenten met bron `care`; health checks: soort `health-check` (`klantportaal/scherm.js:512-513`). Het supportadres en -nummer komen uit de vaste contactregel `CONTACT` van het Care-rapport (`klantportaal/routes.mjs:198`).
- **Gegevens:** leest `care_contract`, `gebruiker`, `werk_terugkerend`, `werkitem`, `klant_document`; uren via `care/rapport.mjs`.
- **Toets:** `klantportaal/toets.mjs:48`, `klantportaal/toets.mjs:53`, `klantportaal/toets.mjs:182`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `huidigePeriode`, `plusMaand`, `SUPPORT` | `klantportaal/routes.mjs:187`, `:184`, `:198` |
| `onderhoud`, `contactPaneel` | `klantportaal/scherm.js:510`, `klantportaal/scherm.js:389` |
