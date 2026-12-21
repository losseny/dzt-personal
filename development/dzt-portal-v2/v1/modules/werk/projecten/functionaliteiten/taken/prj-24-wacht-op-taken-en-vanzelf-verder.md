# PRJ-24 Wacht op taken en vanzelf verder

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een taak vastleggen op welke andere taken van hetzelfde project hij wacht. Is de laatste daarvan klaar en staat de wachtende taak nog op Wacht, dan gaat hij één keer naar Te doen, met een regel in het projectlog en een belletje voor wie hem heeft.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:839`).
- **Wie:** zetten: alleen de projectleider van dit project en de eigenaar, met `werk.gebruiken` (`werk/projecten.mjs:904-908`); de rest ziet het alleen (`werk/scherm.js:4220-4227`). Vanzelf verder: wie de laatste taak klaar zet.
- **Schermen:** Werk, taakvenster, Wacht op taken met een vinkje per andere open taak als `mag_wachten` waar is; een vinkje bij een taak op Te doen zet hem op Wacht (`werk/scherm.js:4214-4227`, `werk/projecten.mjs:380`). Waiting for in de zijbalk en in de kop (`werk/scherm.js:2176`, `werk/scherm.js:2256-2260`).
- **Routes, functie of taak:** `PUT /api/projectstappen/:id` met `wacht_op_taken` (`werk/projecten.mjs:904-911`, `werk/projecten.mjs:924`); `zetWachtOp` (`werk/projecten.mjs:189-199`); `wachtVrij` vanuit `PUT` en `POST …/af` (`werk/projecten.mjs:206-226`, `werk/projecten.mjs:799`, `werk/projecten.mjs:923`).
- **Regels:**
  - Hooguit 20 andere taken van dit project, zonder dubbelen en niet de taak zelf (`werk/projecten.mjs:909-910`). Niet samen met verplaatsen naar een ander project (`werk/projecten.mjs:901`).
  - Het project wordt vergrendeld; een kring (A wacht via B op A) geeft 400 (`werk/projecten.mjs:190-194`). Alleen de relaties binnen dit project worden vervangen (`werk/projecten.mjs:195-197`).
  - Vanzelf verder: alleen taken op `wacht` zonder andere open blokkerende taak; status naar `todo` (`werk/projecten.mjs:208-214`). Per taak een regel `update` met bron `wachtop` in `project_log`, een inboxmelding met een vaste sleutel en audit `projectstap.wacht_vrij` (`werk/projecten.mjs:218-224`). Terugzetten doet dit nooit (`werk/projecten.mjs:203`).
- **Gegevens:** schrijft `projectstap_relatie`, `projectstap`, `project_log`, `audit_event`; roept `inbox_meld` aan.
- **Toets:** `werk/toets.mjs:741-780`; `werk/toets-partner.mjs:131`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetWachtOp`, `wachtVrij` | `werk/projecten.mjs:189`, `werk/projecten.mjs:206` |
| `wachtTaken` in `stapBlad` | `werk/scherm.js:4220` |
