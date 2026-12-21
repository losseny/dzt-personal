# OFF-26 Import vastleggen en automatisch koppelen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de PDF opnieuw lezen en als offerte met bron `import` vastleggen, als concept of als verstuurd. Is de klant zeker, dan importeert
  het scherm meteen (`automatisch: true`) en kiest de server klant, kans, bedrag en status. Anders vult de gebruiker de kaart in en drukt
  Bevestig. Een nieuw label op een bestaande import, of een gekozen bestaande import, wordt een nieuwe versie van dezelfde offerte.
- **Stand in v1:** aan (`sales.mjs:754-833`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:758`).
- **Schermen:** `offerteImportVenster`: bij automatisch de kaart "Geïmporteerd · gekoppeld aan …" met Wijzig en Open, anders de voorstelkaart
  met klant, nieuwe versie van, kans, status, bedrag en Aanpassen (`sales/schermen.js:424-444`, `sales/schermen.js:458-557`).
- **Routes, functie of taak:** `POST /api/offerteimport` (`sales.mjs:757`).
- **Regels:**
  - de server leest de PDF zelf opnieuw; een bedrag komt alleen uit die lezing: `kit`, één gekozen bedrag uit de gevonden bedragen, of geen
    (`sales.mjs:516-529`, `sales.mjs:798`);
  - gecorrigeerde velden met maximale lengtes; nummer in hoofdletters, cijfers en streepjes; label als `v1.0`; datum en geldig tot nodig en
    geldig tot niet vóór de datum; titel nodig (`sales.mjs:494-514`);
  - een meegestuurde HTML 20 tot 800.000 tekens met een `<html`-tag (`sales.mjs:765`);
  - `versie_van`: een gekozen import zonder akkoord, niet bij een estimate of automatisch; het nummer van de offerte wordt dat van de nieuwe
    PDF (`sales.mjs:768-777`, `sales.mjs:823`);
  - een bestaande offerte met fout geeft 409 met het id (`sales.mjs:778`);
  - automatisch: geen `klant_id` meesturen; de klant moet zeker zijn, anders 409 (`sales.mjs:780-784`); de kans alleen als die zeker en nog
    vrij is (`sales.mjs:785-788`); het bedrag uit de kit of het ene aanbevolen bedrag (`sales.mjs:789`); status verstuurd, of concept bij een
    nieuwe versie van een concept (`sales.mjs:790`);
  - zeker rust alleen op FACTUUR AAN: de eerste regel als naam (zonder spaties) of een adres op een domein dat bij precies die klant staat;
    rail, metadata, contactblok en het e-mailveld tellen alleen voor het voorstel; een nieuwe versie is alleen zeker als het label numeriek
    nieuwer is (`sales.mjs:544-572`);
  - status concept of verstuurd; btw in basispunten (`sales.mjs:793`, `sales.mjs:796-797`); de klant moet actief zijn (`sales.mjs:799`);
  - een vrij nummer in de vorm `OF-<jaar><nn>` krijgt zijn plek in de jaarreeks, met hetzelfde slot als een nieuwe offerte (`sales.mjs:804-807`);
  - een nieuwe versie hoort bij dezelfde klant (409 anders); een verstuurde oude versie vervalt eerst via terug naar concept
    (`sales.mjs:815-821`);
  - verstuurd gaat via `statusWissel` en legt dus een vaste versie vast (`sales.mjs:825`);
  - een import wordt nooit een offertedossier en maakt nooit een klant aan (`sales.mjs:439-440`, `sales.mjs:466`);
  - audit `offerte.geimporteerd` met sha256, versie, status, nieuw, klant en de reden van automatisch koppelen (`sales.mjs:828-829`).
- **Gegevens:** schrijft `offerte`, `offerte_versie`; leest `klant`, `deal`; via de koppeling `importKoppeling` de domeinen van klanten
  (module `klanten`).
- **Toets:** `toets-offerteimport.mjs:153`, `toets-offerteimport.mjs:177`, `toets-offerteimport.mjs:208`, `toets-offerteimport.mjs:262`, `toets-offerteimport.mjs:285`, `toets-offerteimport.mjs:376`.
- **Zekerheid:** `[gecontroleerd]`; hoe `importKoppeling` (klanten) een domein of kans zeker noemt is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offerteimport'`, `importVelden`, `importRegels` | `sales.mjs:757`, `sales.mjs:497`, `sales.mjs:517` |
| `klantVoorstel`, `labelNieuwer`, `kansBezet` | `sales.mjs:554`, `sales.mjs:572`, `sales.mjs:410` |
| `geimporteerd`, `bevestig` (scherm) | `sales/schermen.js:424`, `sales/schermen.js:523` |
| Achteraf twee imports samenvoegen tot versies (beheerscript, OFF-40) | `scripts/offerte-versie-samenvoegen.mjs:1-4` |
