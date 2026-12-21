# ASS-10 Het blok tonen in Command: navigeren, de pil en Terug

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** komt er een opdracht binnen, dan gaat Command naar het scherm van dat blok en toont onderaan een zwevende pil "Uit het gesprek: <blok>" met Terug. Een herhaalde opdracht (bij het opnieuw verbinden) navigeert niet maar toont "Laatst uit het gesprek: <blok>" met Toon.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** de eigenaar in Command (de stroom is alleen voor hem, ASS-08).
- **Schermen:** Command. Blokken met een eigen scherm openen dat scherm: `dag` naar `#dagbeeld`, `concepten` naar `#concepten`, `concept` naar `#concepten?id=`, `qr` naar `#qr`, `groei` naar `#groei`, `leren` naar `#groei/l…`, `financien` naar `#financien`; de rest naar `#scherm?blok=…` (`app.js:3938-3949`).
- **Routes, functie of taak:** geen route; `schermToon`, `schermNaar`, `schermPil`, `schermUit` (`app.js:3951-3991`).
- **Regels:**
  - Een opdracht met hetzelfde nummer `n` als de vorige wordt niet nog eens getoond (`app.js:3951-3953`).
  - Terug gaat naar wat er stond vóór het gesprek; was dat leeg of zelf een blok, dan `#vandaag` (`app.js:3950`, `app.js:3959`, `app.js:3978`).
  - Navigeert de gebruiker zelf ergens anders heen, dan gaat de pil weg (`app.js:3982-3985`).
  - Een korte animatie, behalve bij de instelling voor minder beweging (`app.js:3964-3965`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden voor de app-kant; `scherm/toets.mjs:40` dekt de bezorging aan de serverkant.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SCHERM`, `SCHERM_NAAM` | `app.js:3926`, `app.js:3927` |
| `schermAdres`, `schermTerug`, `schermToon`, `schermNaar`, `schermPil`, `schermUit` | `app.js:3938`, `app.js:3950`, `app.js:3951`, `app.js:3957`, `app.js:3972`, `app.js:3987` |
