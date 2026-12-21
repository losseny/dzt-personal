# TPO-23 Eén toets los draaien

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke stap van de keten is ook los te draaien: een poort, de hoofdtoets of de toets van één module.
- **Stand in v1:** aan.
- **Wie:** wie een commando kan draaien in een werkmap.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de scripts in `package.json` waarvan de naam met `toets:` begint; daarnaast `node <bestand>`.
- **Regels:**
  - `package.json` heeft 104 scripts waarvan de naam met `toets:` begint, inclusief `toets:bouw` en `toets:keten` (eigen telling op 20 december 2026; de eerste staat op `package.json:17`, de laatste op `package.json:188`).
  - `npm run toets:bouw` draait de bouwpoort en `uitrol-toets.mjs`; `npm run toets:keten` draait de 149 stappen met `&&` achter elkaar, zonder slot, zonder versiecontrole van Node en zonder tijdenlog (`package.json:17-18`).
  - Een losse toets gaat niet door het toetsslot (`package.json:16` is het enige script dat `toets-slot.mjs` noemt).
  - Een aantal stappen van de keten is geen toetsbestand maar een module met een vlag of een eigen toetsdeel: bijvoorbeeld `node backup.mjs --toets`, `node achtergrond.mjs --toets`, `node privacyfilter.mjs --toets`, `node ai-route.mjs --toets`, `node geld.mjs --toets`, `node koppeling.mjs --toets`, `node payroll/payroll.mjs --toets`, `node werk/projectauto.mjs toets`, `node vandaag/takenlijst.mjs toets`, `node adresteller.mjs`, `node werk/escalatie.mjs`, `node werk/meetingrapport.mjs`, `node werk/signalen.mjs` (`package.json:18`).
  - Tien bestanden met `toets` in de naam staan niet als stap in de keten (naast de drie hulpbestanden `toets-keten.mjs`, `toets-slot.mjs`, `toetsdb.mjs`): `werklijst-toets.mjs`, `wachter-toets.mjs`, `klantportaal/toets-webauthn.mjs`, `vandaag/toets-moment.mjs`, `mail/koppelregel-toets.mjs`, `mail/weergave-toets.mjs`, `dag/toets-denktank.mjs`, `dag/toets-werkblok.mjs`, `dag/toets-reis.mjs`, `webofferte/toets-zip.mjs` (eigen vergelijking van de bestandsnamen met `package.json:17-18`). Of een andere toets ze aanroept, is niet onderzocht `[onbekend]`.
- **Gegevens:** geen.
- **Toets:** niet van toepassing.
- **Zekerheid:** `[gecontroleerd]` voor wat in `package.json` staat; de toetsen zelf horen bij hun modules en zijn hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De scripts `toets:*` | `package.json:17-188` |
| De lijst van toetsbestanden per module | `inventaris/toetsen.md` (in deze documentatie) |
