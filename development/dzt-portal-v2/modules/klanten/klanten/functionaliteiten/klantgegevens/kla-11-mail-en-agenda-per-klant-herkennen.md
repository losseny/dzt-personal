# KLA-11 Mail en agenda per klant herkennen zonder gok

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de regel die bepaalt bij welke klant een mailadres of een deelnemer van een afspraak hoort: op heel adres of op domein en alleen als dat bij precies één klant hoort.
- **Stand in v1:** aan, zonder flag. `[gecontroleerd]`.
- **Wie:** geen scherm; gebruikt door KLA-01, KLA-03, KLA-37, KLA-38 en KLA-39.
- **Schermen:** geen scherm. Command noemt wat niet meetelt omdat het ook bij een andere klant hoort (`app.js:9009`) en wanneer er geen domein of adres bekend is (`app.js:9007-9008`).
- **Routes, functie of taak:** `sleutelsVan`, `toewijzing`, `klantVanAdres`, `afspraken`, `klantPerAfspraak` (`klanten/kern.mjs:86-156`); `toewijzen` en `basisVan` (`klanten/routes.mjs:95-99`, `klanten/routes.mjs:107-123`).
- **Regels:** domeinen komen uit het veld Domeinen en het Email-veld van het gekoppelde profiel; van contactpersonen alleen het hele adres (`klanten/kern.mjs:86-92`); algemene mailproviders uit de lijst `ALGEMEEN` en het eigen domein `EIGEN_DOMEIN` tellen nooit als domein (`klanten/kern.mjs:16-19`, `klanten/kern.mjs:88`); automatische afzenders tellen niet (`klanten/kern.mjs:89`); een sleutel die bij meer dan één klant hoort, telt voor geen van beide en staat onder `gedeeld` (`klanten/kern.mjs:94-110`); eerst het hele adres, dan het domein (`klanten/kern.mjs:112-117`); bij een afspraak tellen alleen deelnemers die niet de gebruiker zelf en geen zaal zijn (`klanten/kern.mjs:129`, `klanten/kern.mjs:152`); een afspraak met twee klanten krijgt geen klant (`klanten/kern.mjs:153`). In mail: de afzender bij inkomend, de ontvangers en cc bij uitgaand (`klanten/routes.mjs:117-118`).
- **Gegevens:** leest de klantgegevens van KLA-10; `mail_messages`, `mail_weging`, `mailbox_grants`, `app_users`.
- **Toets:** `klanten/toets.mjs:91` (per afspraak), `klanten/toets.mjs:190` (mail per grant), `klanten/toets.mjs:297`.
- **Zekerheid:** `[gecontroleerd]`. De koppelregel van Mail (`mail/koppelregel.mjs`) gebruikt delen hiervan; niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sleutelsVan`, `toewijzing`, `klantVanAdres` | `klanten/kern.mjs:87`, `klanten/kern.mjs:99`, `klanten/kern.mjs:113` |
| `afspraken`, `klantPerAfspraak` | `klanten/kern.mjs:123`, `klanten/kern.mjs:148` |
| `basisVan` | `klanten/routes.mjs:107` |
