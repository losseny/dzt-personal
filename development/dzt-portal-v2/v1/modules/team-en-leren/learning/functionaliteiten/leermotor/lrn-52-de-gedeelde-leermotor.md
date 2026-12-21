# LRN-52 De gedeelde leermotor

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** pure functies die Learning en het leertraject in Groei allebei gebruiken: datums en werkdagen, taalcontrole, de getal- en citaatregel, de markeringen en de parser van een sessie, de linkcontrole, de poging-lus, de herhaling na 3 en 14 dagen en de keuze van de vorm.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** geen gebruiker; code.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `leren/motor.mjs`: `dagNL`, `uurNL`, `plus`, `werkdag`, `maandag`, `zondag`, `komendeWerkdagen` (`leren/motor.mjs:10-19`); `norm`, `woorden`, `isNederlands` (`leren/motor.mjs:23-33`); `citaatFout`, `zinZonderBron` (`leren/motor.mjs:42-58`); `BEGIN`, `EINDE`, `pakDelen`, `delenTekst` (`leren/motor.mjs:62-77`); `keurWebLinks` (`leren/motor.mjs:85-101`); `STOP`, `probeer` (`leren/motor.mjs:106-120`); `herhaalVoor` (`leren/motor.mjs:128-142`); `kiesVorm` (`leren/motor.mjs:145-151`).
- **Regels:**
  - Geen database en geen schema in dit bestand: wat een traject leest of opslaat, staat in dat traject (`leren/motor.mjs:6-7`).
  - Nederlands: minstens 8 procent Nederlandse functiewoorden en meer dan vier keer zoveel als Engelse (`leren/motor.mjs:29-33`); het commentaar noemt dit een woordtelling, geen taaldetectie (`leren/motor.mjs:28`).
  - Een citaat van 15 woorden of meer is te lang; meer dan één citaat van 6 woorden of meer is te veel (`leren/motor.mjs:42-47`).
  - `STOP` houdt de poging-lus op bij login, limiet, ontbrekende CLI, toets of AI uit (`leren/motor.mjs:106`).
  - `kiesVorm` wordt in Learning niet aangeroepen (niet gevonden in de gelezen bestanden van `learning/`).
  - Andere modules gebruiken `dagNL` en `plus` ook (`groei/rapport.mjs:13`, `team/jedag.mjs:19`, `teambord/routes.mjs:24`, `kantoor/vraag.mjs:23`).
- **Gegevens:** geen.
- **Toets:** `learning/toets.mjs:77-78` (Groei nooit in Learning: de motor importeert geen Groei); de regels via de keuring in `learning/toets.mjs:84-171`.
- **Zekerheid:** `[gecontroleerd]`. Het gebruik door Groei is niet gelezen (Privé).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Datums en werkdagen | `leren/motor.mjs:10` |
| `isNederlands`, `zinZonderBron`, `citaatFout` | `leren/motor.mjs:29`, `leren/motor.mjs:54`, `leren/motor.mjs:42` |
| `pakDelen`, `keurWebLinks`, `probeer`, `herhaalVoor`, `kiesVorm` | `leren/motor.mjs:67`, `leren/motor.mjs:85`, `leren/motor.mjs:111`, `leren/motor.mjs:128`, `leren/motor.mjs:145` |
