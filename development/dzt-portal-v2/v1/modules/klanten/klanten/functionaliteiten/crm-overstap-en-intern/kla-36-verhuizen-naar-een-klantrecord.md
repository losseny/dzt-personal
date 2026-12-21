# KLA-36 Verhuizen naar één klantrecord

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script dat het profiel van elke klantpagina naar `klant.profiel` en de contactpersonen naar `klant_contact` verhuist, zodat er één klantrecord is. Een klantpagina zonder klant in de database krijgt een koppeling of een nieuwe klant.
- **Stand in v1:** aan als script: `node klanten/crm-db.mjs --naar-klant`, met `--droog` om alles terug te draaien (`klanten/crm-db.mjs:126-137`). Daarna hoort `crm.klanttabel` aan te gaan (`migraties/1283-klantprofiel-en-contacten.sql:5`); het script zet die flag zelf niet. `[gecontroleerd]`.
- **Wie:** de rol eigenaar van de database (`klanten/crm-db.mjs:129`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `naarKlanttabel` (`klanten/crm-db.mjs:92-124`).
- **Regels:** idempotent: een klant die al een profiel heeft of een contactpersoon die al staat, blijft (`klanten/crm-db.mjs:86`, `klanten/crm-db.mjs:113`, `klanten/crm-db.mjs:120`); een pagina zonder klant: via de lijst `samen` alleen de contactpersonen naar een opgegeven klant, anders koppelen aan precies één actieve, nog niet gekoppelde klant met dezelfde naam (methode `exacte_naam`), anders een nieuwe klant (methode `handmatig`) (`klanten/crm-db.mjs:87-88`, `klanten/crm-db.mjs:100-110`); het profiel krijgt alle velden behalve de naam (`klanten/crm-db.mjs:111-114`); alles in één transactie, `--droog` eindigt met `ROLLBACK` (`klanten/crm-db.mjs:131-135`). In de aanroep staan een vast e-mailadres, een vast klant-id en een patroon op een klantnaam (`klanten/crm-db.mjs:127`, `klanten/crm-db.mjs:132-134`; namen niet overgenomen).
- **Gegevens:** leest `crm_pagina`, `externe_ref`, `klant`, `gebruiker`; schrijft `klant` (`profiel`, `crm_url`, nieuwe rijen), `klant_contact`, `externe_ref`.
- **Toets:** `klanten/toets-crm.mjs:96-131`.
- **Zekerheid:** `[gecontroleerd]`. Of het script in productie draaide en of `crm.klanttabel` aan staat, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `naarKlanttabel`, `KLANTTABEL_VLAG` | `klanten/crm-db.mjs:92`, `klanten/crm-db.mjs:33` |
