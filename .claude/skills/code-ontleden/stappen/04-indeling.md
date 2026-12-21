# Stap 4: de indeling in domeinen en modules

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [03-inventaris.md](03-inventaris.md). Volgende: [05-sjabloon-en-proef.md](05-sjabloon-en-proef.md).

**Wat je doet:** elk bestand van de repo aan precies één module toewijzen. **Wat je bereikt:** niets wordt twee keer en niets
wordt nul keer beschreven en het werk is te verdelen.

## Waar je de indeling op baseert

1. **Het menu of de onderdelen zoals de gebruiker ze kent.** Bij het portaal: de lijst `MODULES` in `dzt-schil.js` met de groepen.
2. **De kop van het grootste bestand per map.** Haal per map het grootste codebestand en de eerste regels van zijn commentaar op.
3. **De bestaande architectuurbeschrijving**, als bron en niet als bewijs.

Een module is een onderdeel dat een gebruiker of beheerder als één ding herkent. Een functionaliteit loopt vaak over meer mappen;
een map is dus niet vanzelf een module.

## Hoe groot mag een module zijn

- De proefmodule van het portaal besloeg ruim 6.000 regels code en is door één schrijver goed beschreven. Mappen met ruim 10.000
  regels (`mail/`, `kantoor/`, `werk/`) zijn per bestand over meer modules verdeeld. Dat zijn waarnemingen van één project, geen norm.
- Eén heel groot schermbestand of serverbestand hoort bij één module; de andere modules beschrijven hun eigen deel eruit.
- Een map `scripts/` met beheeropdrachten: verdeel hem meteen per bestand over de modules. Bij het portaal stond hij eerst als
  geheel bij uitrol; 43 van de 47 scripts bleken van een andere module (besluit Losseny, 21 december 2026).

## Het script

`scripts/indeling.py`: de toewijzing staat in de lijst `DOMEINEN` in het script. Per module: naam (mapnaam), code (drie hoofdletters,
uniek), wat, `mappen` (hele mappen), `bestanden` (losse bestanden in de hoofdmap), `delen` (een verdeelde map: een lijst bestanden of
`REST`) en `let_op` (wat de schrijver moet weten).

```bash
python3 -I <map van het project>/scripts/indeling.py <pad van de kopie>          # maakt aanpak/indeling.md en modules/modules.md
python3 -I <map van het project>/scripts/indeling.py <pad van de kopie> --json   # de lijst voor de schrijvers
```

Het script meldt elk bestand dat niet of dubbel is toegewezen. Ga niet verder voor het 0 fouten meldt.

## Voorleggen

Zet `indeling_status` in `project.json` op "voorstel" en leg de indeling voor aan Losseny: het aantal domeinen en modules en de
twijfelgevallen (bestanden die je op de naam hebt toegewezen zonder ze te lezen, mappen die mogelijk gesplitst moeten worden). Na
zijn akkoord: status "besloten", met datum en citaat.

## Mappen voor de documentatie

`modules/<domein>/<module>/`. Elke map heeft een hoofdbestand met de naam van de map; het script maakt `modules/modules.md` en per
domein `modules/<domein>/<domein>.md` met de stand per module.

## Klaar als

Het script 0 fouten meldt en Losseny de indeling heeft goedgekeurd. Bij het portaal: 1286 bestanden, 55 modules, 12 domeinen.
