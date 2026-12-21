# SVC-15 Interne opmerking en bericht aan de klant

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een opmerking in het werklog. Standaard intern; @voornaam meldt een collega. Met Aan de klant (Mijn DZT) een bericht dat de klant bij dit ticket in Mijn DZT leest. Er gaat geen mail en geen push naar de klant.
- **Stand in v1:** achter `werk` en `werk.schrijver`; aan de klant ook achter de flag `klantportaal`, beginwaarde false (`werk/routes.mjs:604`). `[gecontroleerd]`.
- **Wie:** wie het item mag wijzigen; aan de klant alleen `werk.gebruiken` (`werk/routes.mjs:603`).
- **Schermen:** het veld onder het werklog (`werk/scherm.js:1599-1616`); Terug bij een pooltaak (SVC-50); Opmerking bij een storing (SVC-39).
- **Routes, functie of taak:** `POST /api/werk/:id/opmerking` (`werk/routes.mjs:595-617`).
- **Regels:** 1 tot 20000 tekens (`werk/routes.mjs:599`). Aan de klant alleen bij een ticket met een klant die `klant_ziet` heeft en een actief klantaccount, ook via de integrator (`werk/routes.mjs:604-606`) en nooit met een foto (`werk/routes.mjs:601`). Intern wordt soort `notitie`, aan de klant soort `portaal` en niet intern (`werk/routes.mjs:608-609`). Audit `werkitem.opmerking` of `werkitem.portaalbericht` (`werk/routes.mjs:612`). Het antwoord noemt wie door @naam gemeld werd, met dezelfde regel als de trigger (`werk/routes.mjs:614-616`). Het scherm toont het vinkje alleen als `mijn_dzt` waar is (`werk/scherm.js:1603`).
- **Gegevens:** schrijft `werkbericht`, `werkitem` (`gewijzigd`); leest `klant_toegang`, `gebruiker`.
- **Toets:** `werk/toets-service.mjs` (opmerking).
- **Zekerheid:** `[gecontroleerd]`; de melding via de trigger is alleen in de migratie gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/opmerking'` | `werk/routes.mjs:595` |
| `opmerkingVeld` | `werk/scherm.js:1599` |
| trigger `werkbericht_inbox` | `migraties/1222-mijn-gesprek.sql:26` |
