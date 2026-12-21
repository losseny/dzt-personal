# HRO-11 Claude leest en schrijft in HR

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in zijn eigen gesprek met Claude kan de eigenaar HR laten lezen (`hr_lezen`) en laten schrijven (`hr_schrijven`): een map maken of bijwerken, een item toevoegen, wijzigen of weghalen. Elk antwoord geeft een link naar het scherm.
- **Stand in v1:** aan, alleen in de lokale MCP: de tools worden alleen geregistreerd met `hr: true` (`mcp-tools.mjs:74`); dat zet alleen `mcp.mjs` (`mcp.mjs:274`). De koppeling op afstand heeft ze niet (`mcp-tools.mjs:53-54`, `mcp-tools.mjs:643-644`).
- **Wie:** de eigenaar; de API-routes weigeren de agent (`server.mjs:392`).
- **Schermen:** geen; de link `/portaal#hr` of `/portaal#hr/<id>` in het antwoord (`mcp-tools.mjs:664`, `mcp-tools.mjs:667`, `mcp-tools.mjs:706`).
- **Routes, functie of taak:** `hr_lezen` (`mcp-tools.mjs:653`) roept `GET /api/hr` of `GET /api/hr/:id` aan; `hr_schrijven` (`mcp-tools.mjs:670`) roept `POST /api/hr`, `PUT /api/hr/:id`, `POST /api/hr/:id/item` of `PUT /api/hritem/:id` aan.
- **Regels:**
  - `hr_lezen` zonder id geeft de mappen met alleen de eerste 300 tekens van de notitie (`mcp-tools.mjs:664`); met id de hele map met stand, cijfers en items (`mcp-tools.mjs:666-667`).
  - `hr_schrijven` weigert als functie, notitie, titel of tekst een IBAN of een BSN van negen cijfers aaneen bevat dat de elfproef doorstaat (`mcp-tools.mjs:646-650`, `mcp-tools.mjs:693`).
  - Wijzigen zonder `row_version` wordt geweigerd (`mcp-tools.mjs:694`).
  - Wat Claude schrijft krijgt `bron: 'claude'` (`mcp-tools.mjs:696`, `mcp-tools.mjs:701`); een nieuw item krijgt altijd een `opdracht_id` (`mcp-tools.mjs:701`).
  - Het schema van een item kent geen bestand (`mcp-tools.mjs:684-690`).
  - De beschrijving van de tools vraagt geen totaalcijfer te maken, de gegevens alleen in dit gesprek te gebruiken en geen BSN, ID-nummers, bankgegevens of medische details te schrijven (`mcp-tools.mjs:658-659`, `mcp-tools.mjs:675-676`). Of het model zich daaraan houdt, ligt buiten de code `[onbekend]`.
- **Gegevens:** via de routes `hr_medewerker` en `hr_item`.
- **Toets:** `hr/toets.mjs:46-63` (niet op afstand, aanroepen, `opdracht_id`, stand en cijfers in `hr_lezen`).
- **Zekerheid:** `[gecontroleerd]`; hoe de lokale MCP zich bij de server als eigenaar meldt, is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `registreerHr`, `heeftPersoonsnummer`, `HR_TOOLS` | `mcp-tools.mjs:652`, `mcp-tools.mjs:650`, `mcp-tools.mjs:54` |
