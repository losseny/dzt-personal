# KPO-51 Keuzes indienen of de offerte accepteren

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lezer vinkt opties aan, vult naam, bedrijf en e-mail in, gaat akkoord met de voorwaarden en kiest Submit (keuzes indienen) of Accept. De server rekent het totaal zelf en legt het besluit vast. De offerte verandert niet; DZT bevestigt het akkoord later (KPO-55).
- **Stand in v1:** aan (zie KPO-48 voor de flag).
- **Wie:** rol `klant` of een linkgast; nooit de eigenaar of een meekijker (`webofferte/webofferte.mjs:371`, `webofferte/webofferte.mjs:416`).
- **Schermen:** de pagina zelf (`webofferte/sjabloon.mjs:58-63`).
- **Routes, functie of taak:** `POST` en `GET .../api/accept` (`webofferte/webofferte.mjs:476-489`); `besluit`, `rekenTotaal`, `keurOpties`, `recordUit` (`webofferte/webofferte.mjs:410-466`, `:114-118`, `:121-126`, `:129-131`).
- **Regels:** naam, bedrijf, e-mail en `ok` verplicht (`webofferte/webofferte.mjs:413-414`). Een andere hash dan die van de bundel geeft 409 (`webofferte/webofferte.mjs:415`, `webofferte/webofferte.mjs:418`). Een linkgast moet het adres van de link gebruiken (`webofferte/webofferte.mjs:420`). Accept op een raming (`binding` false) geeft 400 (`webofferte/webofferte.mjs:421`). Na een akkoord niets meer: 409 met het record (`webofferte/webofferte.mjs:422-423`). Alleen op een uitgegeven versie; accept niet na `valid_until` (`webofferte/webofferte.mjs:424-425`). Hooguit 20 besluiten per dag per account of link (`webofferte/webofferte.mjs:31`, `webofferte/webofferte.mjs:440`). Totaal = basis plus gekozen eenmalige opties met bedrag; terugkerende posten apart (`webofferte/webofferte.mjs:114-118`). Vastgelegd: servertijd, IP, user-agent, het e-mailadres van het account naast het getypte en een markering als die verschillen (`webofferte/webofferte.mjs:442-453`). Eén akkoord per versie, ook bij twee verzoeken tegelijk: rijslot plus unieke index (`webofferte/webofferte.mjs:372`, `webofferte/webofferte.mjs:448-458`, `migraties/1232-webofferte.sql:72`). Bewaren 7 jaar, geen DELETE (`migraties/1232-webofferte.sql:10`). Audit `webofferte.submit` of `webofferte.accept` (`webofferte/webofferte.mjs:463`).
- **Gegevens:** schrijft `offerte_web_besluit`, `werkitem`, `werkbericht`, `audit_event`.
- **Toets:** `webofferte/toets.mjs:172`, `:181`, `:220`, `:229`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `besluit`, `rekenTotaal`, `keurOpties` | `webofferte/webofferte.mjs:410`, `:114`, `:121` |
| `laatsteRecord`, `recordUit` | `webofferte/webofferte.mjs:361`, `:129` |
