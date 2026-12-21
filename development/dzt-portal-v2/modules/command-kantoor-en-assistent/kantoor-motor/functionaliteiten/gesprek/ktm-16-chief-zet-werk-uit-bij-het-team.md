# KTM-16 Chief zet werk uit bij het team

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Chief (en een medewerker voor wat niet bij hem hoort) zet een opdracht door naar een collega. Die krijgt een eigen vraag met zijn eigen bureau en rechten, antwoordt en stelt voor wat hij mag. Het antwoord komt ook terug in het gesprek met Chief.
- **Stand in v1:** aan, zonder Ja van de eigenaar: doorzetten zelf is intern (`kantoor/motor.mjs:985-991`). `[gecontroleerd]`
- **Wie:** het model namens Chief of een medewerker; nooit de Board, nooit bij Zoek uit en niet op een opdracht die al van Chief kwam (`kantoor/motor.mjs:889-891`).
- **Schermen:** het gesprek met Chief (KTM-14).
- **Routes, functie of taak:** actie `delegeer` (keuring `kantoor/kern.mjs:491-505`); `delegeer` in de motor (`kantoor/motor.mjs:421-441`).
- **Regels:** nooit naar Chief, de Board of zichzelf (`kantoor/kern.mjs:493`); opdracht hooguit `MAX_OPDRACHT` = 500 tekens (`kantoor/kern.mjs:620`, `kantoor/kern.mjs:494`). Een getal in de opdracht dat niet in de feiten staat, wordt "…"; een id uit de context blijft heel (`kantoor/kern.mjs:496-504`). De collega krijgt de zaak vooraan en zijn eigen meldingen, hooguit 25 (`kantoor/motor.mjs:432-435`). Lukt doorzetten niet, dan zegt het antwoord dat (`kantoor/motor.mjs:967-969`, `kantoor/motor.mjs:992-995`). Het antwoord van de collega komt als `-terug` bij Chief, met "Wacht op jouw ja" als er een voorstel is (`kantoor/motor.mjs:1014-1016`). Adressen voor een nieuwe mail komen bij een opdracht van Chief alleen uit de eigen woorden van de eigenaar (`kantoor/motor.mjs:899-900`).
- **Gegevens:** schrijft `kantoor_bericht`, `kantoor_open`.
- **Toets:** `kantoor/toets.mjs:693`, `kantoor/toets.mjs:736-790`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `delegeer` (motor), tak `delegeer` in `keurEen`, de doorzet-zin | `kantoor/motor.mjs:421`, `kantoor/kern.mjs:491`, `kantoor/motor.mjs:987` |
