# KTH-19 Een melding doen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega meldt wat er gebeurde, eventueel wat hij verwachtte en op welk scherm, met een screenshot als optie. De eigenaar krijgt een belletje (KTH-22) en het model deelt de melding op de achtergrond in (KTH-21).
- **Stand in v1:** aan; geen flag (`kantoor/feedback.mjs:194-257`). `[gecontroleerd]`.
- **Wie:** iedereen met een account behalve de agent: de agent krijgt 404 (`poort`, `kantoor/feedback.mjs:93`, `kantoor/feedback.mjs:195`). Het tweede slot laat de route door op het portaal (`PORTAAL_PAD`, `server.mjs:267`), op de host van de Uren-app (`UREN_PAD`, `server.mjs:239`), voor de stagiair (`server.mjs:328`) en voor de rol marketing (`server.mjs:349`). Een partner heeft de route niet in zijn lijst (`PARTNER_ROUTES`, `server.mjs:341`). De rijbeveiliging laat alleen een rij op de eigen naam toe (`migraties/1062-feedback.sql:38`).
- **Schermen:** de knop Feedback in de schil van het portaal: het venster met "Wat gebeurde er, of wat wil je?" en "Wat verwachtte je?"; het scherm is het pad plus de hash (`dzt-schil.js:730-745`, module schil-en-home). Via Claude met de MCP-tool `feedback_geven` (`urenmcp/mcp.mjs:512-521`, module team-mcp). In Command alleen een verwijzing naar het portaal (`app.js:1433-1434`).
- **Routes, functie of taak:** `POST /api/feedback` met `soort: 'melding'` (`kantoor/feedback.mjs:194`, `kantoor/feedback.mjs:237-256`); `nieuweMelding` (`kantoor/feedback.mjs:135-143`).
- **Regels:**
  - Onbekende velden: 400 (`kantoor/feedback.mjs:200`). Een `uuid` is verplicht (`kantoor/feedback.mjs:201`).
  - `verwacht` en `gebeurd` hooguit 2000 tekens, `scherm` hooguit 200 (`kantoor/feedback.mjs:86`, `kantoor/feedback.mjs:238`); `gebeurd` is verplicht (`kantoor/feedback.mjs:239`).
  - Screenshot: base64 van hooguit 4.200.000 tekens, na decoderen PNG of JPEG op de eerste bytes (`bestandSoort`) en hooguit 3 MB (`kantoor/feedback.mjs:241-246`).
  - Dezelfde `uuid` van dezelfde gebruiker nog eens geeft het bestaande id terug en doet niets nieuws (`kantoor/feedback.mjs:248-249`).
  - Hooguit 20 meldingen per gebruiker in de laatste 24 uur, anders 429 (`MELDINGEN_PER_DAG`, `kantoor/feedback.mjs:22`, `kantoor/feedback.mjs:136-137`).
  - Opslaan en het belletje in één transactie met de context van de gebruiker (`inLearning`, `kantoor/feedback.mjs:247-251`, `learning/stof.mjs:334-340`); de indeling start pas na de commit (`kantoor/feedback.mjs:133-134`, `kantoor/feedback.mjs:252-255`).
  - In het log alleen id, soort en code (`kantoor/feedback.mjs:10`, `kantoor/feedback.mjs:253`).
  - Command houdt `/api/feedback` buiten de kopie op het toestel (`NIET_LOKAAL`, `app.js:5093`).
- **Gegevens:** schrijft `feedback`; leest `gebruiker`, `project`, `werkitem` (voor het belletje).
- **Toets:** `kantoor/toets-feedback.mjs:38-57`; het slot in `marketing/toets.mjs:52` en `portaal/toets.mjs:5`.
- **Zekerheid:** `[gecontroleerd]`. In de gelezen code stuurt geen scherm een screenshot mee; alleen de toets doet dat (`kantoor/toets-feedback.mjs:41`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/feedback'`, `nieuweMelding`, `tekst` | `kantoor/feedback.mjs:194`, `kantoor/feedback.mjs:135`, `kantoor/feedback.mjs:86` |
| `feedback` in de schil | `dzt-schil.js:730` |
| `bestandSoort` (module vandaag-en-dag) | `dag/routes.mjs`, import op `kantoor/feedback.mjs:15` |
