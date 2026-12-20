# MCP-04 Welke tools een gebruiker krijgt

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De lijst van tools die Claude ziet, hangt af van de schakelaars en van de rechten van de ingelogde collega. Een tool die er niet in staat, bestaat voor die gebruiker niet.
- **Stand in v1:** aan; de uitkomst hangt af van elf flags die allemaal uit beginnen (zie [flags en instellingen](../../flags-en-instellingen.md)).
- **Wie:** de kring: elk account behalve de rollen in `BUITEN_KRING` en het agent-account (`hulp.mjs:13-14`, `urenmcp/mcp.mjs:120`, `urenmcp/mcp.mjs:420`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `groepen` (`urenmcp/mcp.mjs:419-427`), `registreerUren` (`urenmcp/mcp.mjs:1068`), `registreerGroepen` (`urenmcp/mcp.mjs:1115`), `GROEP_VLAG` (`urenmcp/mcp.mjs:69-71`), `RECHT` (`urenmcp/mcp.mjs:76-78`).
- **Regels:** De vijf uren-tools worden altijd geregistreerd, ook als `uren.mcp` uit staat of het account buiten de kring valt (`urenmcp/mcp.mjs:1544`); ze weigeren dan bij de aanroep (`urenmcp/mcp.mjs:121-125`). Buiten de kring of met `uren.mcp` uit: geen enkele groep (`urenmcp/mcp.mjs:420`, `urenmcp/mcp.mjs:423`). Een groep is er als het recht klopt en de eigen vlag aan staat; alle vlaggen komen uit één query op `feature_flag` (`urenmcp/mcp.mjs:422`, `urenmcp/mcp.mjs:425`). Rechten per groep (`urenmcp/mcp.mjs:76-78`): werk en klanten `werk.gebruiken` of `werk.eigen`; offerte `offerte.schrijven`; notities `notitie.schrijven`; factuur alleen de eigenaar (`isEigenaar`, `urenmcp/mcp.mjs:81`); kennis, zoeken, portaal, stijl en bijlagen iedereen in de kring; feedback iedereen in de kring met alleen `uren.mcp` als vlag (`urenmcp/mcp.mjs:71`, `urenmcp/mcp.mjs:77`). `team` is de groep werk plus het recht `werk.gebruiken`; `producten` is de groep offerte plus `product.lezen` (`urenmcp/mcp.mjs:426`). Binnen een groep hangen drie tools aan een extra recht: `ticket_naar_sales` aan `cc.eigenaar` (`urenmcp/mcp.mjs:1210`), `kennis_bijlage_toevoegen` aan `bijlageSchrijver` (`urenmcp/mcp.mjs:1336`, `learning/kennis.mjs:252`) en `klant_aanmaken` aan `beheer.stamdata` (`urenmcp/mcp.mjs:1412`). De bijlagetools vragen de groep kennis en de vlag `learning.kennis.bijlagen` samen (`urenmcp/mcp.mjs:1326`, `learning/kennis.mjs:245`). `isEigenaar` vergelijkt met een e-mailadres dat hard in het bestand staat (`urenmcp/mcp.mjs:80-81`, namen niet overgenomen).
- **Gegevens:** leest `feature_flag` (`urenmcp/mcp.mjs:422`).
- **Toets:** `urenmcp/toets.mjs:184-200`, `urenmcp/toets.mjs:611-615`, `urenmcp/toets.mjs:762-772`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `groepen` | `urenmcp/mcp.mjs:419` |
| `GROEP_VLAG`, `RECHT`, `isEigenaar` | `urenmcp/mcp.mjs:69`, `urenmcp/mcp.mjs:76`, `urenmcp/mcp.mjs:81` |
| `registreerUren`, `registreerGroepen` | `urenmcp/mcp.mjs:1068`, `urenmcp/mcp.mjs:1115` |
| `inKring`, `BUITEN_KRING` | `hulp.mjs:13-14` |
