# VND-55 Een Google-koppeling per medewerker

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het werk bij Google voor vier soorten koppeling per medewerker: agenda (lezen), gmail (concept maken en Verzonden lezen), potlood (één item in de eigen agenda) en verstuur (de knop Verstuur). Elk een eigen token per persoon. Na het koppelen controleert de code dat het account bij het eigen DZT-adres hoort.
- **Stand in v1:** aan, als de Web-client is ingericht (`agenda.mjs:96`).
- **Wie:** de medewerker zelf; state, rechten en audit bewaakt de route in `uren.mjs` (module uren, `agenda.mjs:89-93`).
- **Schermen:** Koppel mijn agenda in het portaal (module uren); de Gmail-koppelingen (module mail).
- **Routes, functie of taak:** `maakKoppel` met `ingericht`, `gekoppeld`, `startUrl`, `rond`, `ontkoppel` (`agenda.mjs:94-138`); `SOORTEN` (`agenda.mjs:35-40`); `pkce` (`agenda.mjs:212`).
- **Regels:**
  - OAuth met PKCE, `access_type: offline`, `prompt: consent` (`agenda.mjs:98-101`, `agenda.mjs:212`).
  - Hoort het account niet bij het eigen adres, dan 403; intrekken alleen als vaststaat dat het een ander account is (`agenda.mjs:109-122`).
  - Ontkoppelen trekt bij Google alleen in als er geen andere koppeling van die persoon blijft (`agenda.mjs:127-137`).
  - DZT Uren roept nooit een verzend-endpoint aan met de gmail-koppeling (`agenda.mjs:26-28`).
- **Gegevens:** tokens in de geheimenopslag, per persoon (`agenda.mjs:5-6`, `agenda.mjs:22`).
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SOORTEN`, `maakKoppel`, `pkce` | `agenda.mjs:35-138`, `agenda.mjs:212` |
