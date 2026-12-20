# SCH-44 De keuring van vorm en inhoud van een document of mail

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor er iets gemaakt wordt, keurt de server de opbouw (welke velden, hoe lang) en de inhoud (wat er nooit in mag staan). Alle fouten komen tegelijk terug.
- **Stand in v1:** aan als deel van SCH-43 en SCH-49; geen eigen flag (`huisstijl/document.mjs:47`, `huisstijl/document.mjs:143`). `[gecontroleerd]`.
- **Wie:** geen eigen recht; loopt binnen de routes.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen eigen route. `keurVorm` (`huisstijl/document.mjs:47-80`), `keurBlok` (`huisstijl/document.mjs:83-115`), `alleTekst` (`huisstijl/document.mjs:118-131`), `keurInhoud` (`huisstijl/document.mjs:143-163`).
- **Regels:** vorm: soort is rapport, roadmap, voorstel, technisch of notitie (`huisstijl/document.mjs:17-18`, `huisstijl/document.mjs:50`); lezer is intern, klant of derde (`huisstijl/document.mjs:19`, `huisstijl/document.mjs:51`); titel 3 tot 120 tekens (`huisstijl/document.mjs:53`); cijfers 2 tot 4 tegels of geen, elk met een bron en bij een raming een rekensom (`huisstijl/document.mjs:59-65`); secties 1 tot 30, elk met 1 tot 60 blokken (`huisstijl/document.mjs:72-75`); een blok is precies één van tekst, lijst, subkop, callout, tabel, fase, code of nieuwe_pagina (`huisstijl/document.mjs:82-85`); een tabel heeft 1 tot 8 kolommen en 1 tot 200 rijen (`huisstijl/document.mjs:103-104`); het hele document is ten hoogste 60000 tekens (`huisstijl/document.mjs:22`, `huisstijl/document.mjs:78`). Inhoud, voor elke lezer: geen IP-adres (`huisstijl/document.mjs:134`, `huisstijl/document.mjs:145`); geen wachtwoord, token of lange sleutel (`huisstijl/document.mjs:135-136`, `huisstijl/document.mjs:146`); drie vaste regels over hoe over een eigen product geschreven wordt (`huisstijl/document.mjs:147-149`). Inhoud, alleen als de lezer niet intern is: bij derde geen enkele klantnaam; bij klant geen andere klant dan die van het document, waarbij een naam die in de eigen klantnaam zit niet telt (`huisstijl/document.mjs:150-158`); geen naam van een leverancier (`huisstijl/document.mjs:159`); geen woord voor inkoop of marge (`huisstijl/document.mjs:137`, `huisstijl/document.mjs:160`). Een klantnaam telt vanaf 4 tekens, een leverancier vanaf 3 (`huisstijl/document.mjs:152`, `huisstijl/document.mjs:159`). De melding noemt de gevonden klant nooit (`huisstijl/document.mjs:141`, `huisstijl/document.mjs:157-158`).
- **Gegevens:** geen eigen tabel; de namen komen uit `klant`, `product_prijs` en de vaste lijst `LEVERANCIERS` van `kantoor/leveranciers.mjs` (`huisstijl/routes.mjs:71-77`).
- **Toets:** `huisstijl/toets.mjs:36`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurVorm`, `keurBlok` | `huisstijl/document.mjs:47`, `huisstijl/document.mjs:83` |
| `keurInhoud` | `huisstijl/document.mjs:143` |
| `IP`, `GEHEIM`, `SLEUTEL`, `GELD_INTERN` | `huisstijl/document.mjs:134-137` |
| `SOORTEN`, `LEZERS` | `huisstijl/document.mjs:17`, `huisstijl/document.mjs:19` |
