# WSC-30 Inkoop, Voortgang en Scope op de projectpagina

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Inhoudelijk horen deze vakken bij de module project-uitvoering (Voortgang, Scope en levering) en bij inkoop (de inkoopfacturen). De projectpagina zelf hoort bij Projecten. Hier staat alleen wat de vakken in de schil doen.

- **Wat:** drie vakken op de projectpagina en één eigen pagina. Inkoop toont de inkoopfacturen op het project met een totaal. Voortgang toont de werklijst van een integratorklus uit een Google Sheet of uit de documentatie, met Bijwerken uit sheet, Status nu en Instellen. Scope en levering toont wat het project moet leveren en wat verzonden of op voorraad is, met een eigen pagina.
- **Stand in v1:** aan. Een vak verdwijnt als de route faalt of niets heeft (`werk/scherm.js:3675`, `werk/scherm.js:3687`, `werk/scherm.js:3736`). `[gecontroleerd]`.
- **Wie:** lezen het team; Instellen, Bijwerken uit sheet en Status nu alleen met `mag_beheer` uit het antwoord, volgens het commentaar de eigenaar of de projectleider (`werk/scherm.js:3678-3680`, `werk/scherm.js:3693`).
- **Schermen:** de vakken `inkoopBlok`, `voortgangBlok`, `scopeBlok` (`werk/scherm.js:3666`, `werk/scherm.js:3684`, `werk/scherm.js:3733`); `#project/<id>/scope` (`scopePagina`, `werk/scherm.js:3747`).
- **Routes, functie of taak:** `GET /api/inkoopproject/:id` (`werk/scherm.js:3669`); `GET /api/voortgang/:id`, `POST /api/voortgang/:id/bijwerken`, `POST /api/voortgang/:id/status`, `PUT /api/voortgang/:id/bron` (`werk/scherm.js:3686`, `werk/scherm.js:3690`, `werk/scherm.js:3724`); `GET /api/projectscope/:id` (`werk/scherm.js:3735`, `werk/scherm.js:3748`).
- **Regels:**
  - Inkoop toont bedragen in euro, creditnota's eraf (`werk/scherm.js:3673-3674`).
  - Bijwerken en Status nu wachten hooguit 120000 ms (`werk/scherm.js:3690`). Status nu zet een PDF in Reports en met een ontvanger een mailvoorstel in Command; versturen blijft een klik (commentaar `werk/scherm.js:3679-3681`).
  - Met plekken in de documentatie komt de stand uit het portaal en niet uit de sheet (`werk/scherm.js:3700-3701`).
  - Scope en levering is alleen lezen en toont nooit een bedrag (`werk/scherm.js:3746`).
- **Gegevens:** de tabellen achter de routes horen bij project-uitvoering en inkoop.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]` voor 3663-3760; de rest van `scopePagina` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `inkoopBlok`, `voortgangBlok`, `voortgangInstellen`, `scopeBlok`, `scopePagina` | `werk/scherm.js:3666`, `werk/scherm.js:3684`, `werk/scherm.js:3713`, `werk/scherm.js:3733`, `werk/scherm.js:3747` |
