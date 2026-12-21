# HOM-29 Nieuwe en oude Home: twee vormen met een wisselknop

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Dezelfde blokken in twee vormen. De nieuwe vorm heeft een kopband met een Nu-kaart, tellers en drie kolommen. De oude vorm heeft een kop, de kaart Volgende en twee kolommen. Een knop wisselt en het toestel onthoudt de keuze.
- **Stand in v1:** aan; de nieuwe vorm is de beginwaarde voor de eigenaar, ieder ander krijgt de oude (`portaal/portaal.js:475`, `portaal/portaal.js:221`). `[gecontroleerd]`.
- **Wie:** De eigenaar (`portaal/portaal.js:252`, `portaal/portaal.js:475-476`).
- **Schermen:** Home.
- **Routes, functie of taak:** Geen route; `homeSkin` (`portaal/portaal.js:219-222`).
- **Regels:** De keuze staat in `localStorage` onder `dzt-home-skin`; zonder opslag geldt hij tot herladen (`portaal/portaal.js:217-221`). De Nu-kaart toont de eerstvolgende afspraak die nog niet voorbij is met hoe lang het nog duurt, anders het ding van de kaart Volgende, anders de tekst dat er niets is (`portaal/portaal.js:482-488`). De zin in de kop telt wat wacht, wat te doen is en de volgende afspraak (`portaal/portaal.js:489-491`). De tellers: te doen vandaag, tickets op Nu, onderweg, wacht op jou (`portaal/portaal.js:776-780`). De rustige Home van de eigenaar laat in de oude vorm de tegels, de beta-tekst, Postvak, Seizoen en Nieuws weg (`portaal/portaal.js:797-799`).
- **Gegevens:** Op het toestel: `dzt-home-skin`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `homeSkin`, `skinMem` | `portaal/portaal.js:219`, `portaal/portaal.js:217` |
| `skin`, `wisselKnop` | `portaal/portaal.js:475-476` |
| De nieuwe vorm | `portaal/portaal.js:481-491`, `portaal/portaal.js:770-789` |
| De oude vorm | `portaal/portaal.js:791-799` |
| `rustig` | `portaal/portaal.js:385` |
