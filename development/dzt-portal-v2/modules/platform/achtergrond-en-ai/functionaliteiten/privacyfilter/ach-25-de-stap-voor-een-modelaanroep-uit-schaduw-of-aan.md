# ACH-25 De stap voor één modelaanroep: uit, schaduw of aan

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een startfunctie van het model haalt haar prompt door `filterStap`. In de stand `uit` gebeurt er niets. In de `schaduw` gaat de gewone tekst naar het model en telt het filter alleen wat het zou doen. In de stand `aan` gaat de tekst met codes naar het model en worden de codes in het antwoord teruggezet.
- **Stand in v1:** de stand komt uit de instelling `privacyfilter`; zonder rij is hij `uit` (`privacyfilter.mjs:187`, `privacyfilter.mjs:238-239`). Er is geen migratie die de rij aanmaakt (gezocht in `migraties/`). Welke stand in productie staat is `[onbekend]`; de documentatie noemt de schaduw (zie [verschillen](../../verschillen-documentatie-en-code.md)).
- **Wie:** geen gebruiker; de stand wordt gezet via ACH-27.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `filterStap(prompt)` (`privacyfilter.mjs:199-216`), `zetFilter` (`privacyfilter.mjs:189`), `filterStand` (`privacyfilter.mjs:190`). Aanroepen: `mail/weging.mjs:89`, `kantoor/motor.mjs:82`, `learning/kennis-aanpassen.mjs:104`, `chat/routes.mjs:252`.
- **Regels:**
  - Het antwoord is `{ prompt, terug, deel, meting }`: de tekst om te sturen, een functie voor de eindtekst, een functie voor tekst die nog binnenkomt en de telling voor ACH-10 (`privacyfilter.mjs:193-198`).
  - `uit` of geen filter geladen: prompt en antwoord blijven gelijk, geen meting (`privacyfilter.mjs:200`).
  - `schaduw`: prompt en antwoord blijven gelijk; de meting bevat de stand, het aantal codes, de codes per soort, `mis` en de milliseconden (`privacyfilter.mjs:208-210`).
  - `aan`: de prompt is de gemaskeerde tekst; `terug` zet de codes terug en zet `onbekend` in de meting; `deel` gebruikt `zetTerugDeel` (`privacyfilter.mjs:211-215`).
  - Mislukt het maskeren in de stand `aan`, dan gooit de stap een fout met code `filter_fout` en gaat er niets naar het model. In de schaduw wordt de meting `codes: 'fout'` (`privacyfilter.mjs:203-207`).
  - In het log komt bij zo'n fout alleen `filter_fout` met de stand, niet de fouttekst (`privacyfilter.mjs:204`).
  - Zonder filter is de stand altijd `uit`; een stand buiten `uit`, `schaduw`, `aan` wordt `uit` (`privacyfilter.mjs:29`, `privacyfilter.mjs:189`).
  - De toets in `achtergrond.mjs` legt per startbestand vast hoe vaak `filterStap(prompt)` voorkomt en hoe vaak een prompt ongefilterd naar de CLI gaat (`achtergrond.mjs:501-507`).
- **Gegevens:** geen tabel in deze functie; de stand in het geheugen van het proces.
- **Toets:** `privacyfilter.mjs:351-376`, `achtergrond.mjs:501-507`.
- **Zekerheid:** `[gecontroleerd]`. De startfuncties zijn alleen op de regels met `filterStap` gelezen; of elke startfunctie `terug` en `deel` op elk antwoord toepast, is niet nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `filterStap`, `zetFilter`, `filterStand` | `privacyfilter.mjs:199`, `privacyfilter.mjs:189`, `privacyfilter.mjs:190` |
| De toets op de startplekken | `achtergrond.mjs:501-507` |
