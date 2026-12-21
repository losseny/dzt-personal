# SVC-47 Push bij een ticket op je naam

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een push naar het eigen toestel als er een ticket op je naam komt, met de vaste tekst "SER-n · nieuw op je naam".
- **Stand in v1:** schaduw: `werk.push` begint false en `werk.push.schaduw` true (`migraties/1121-werk-push.sql:16-19`). In de schaduw wordt alleen vastgelegd wie een push zou krijgen (`werk/push.mjs:37`). `[gecontroleerd]`.
- **Wie:** wie zijn toestel voor Service aanzette in de Uren-app (`push_toestel.werk`, `migraties/1121-werk-push.sql:7`).
- **Schermen:** geen in Service; aanzetten in de Uren-app (module Uren).
- **Routes, functie of taak:** taak `werk-push`, elke `60e3` ms (`server.mjs:2136-2140`); `werkPushRonde` (`werk/push.mjs:21-58`).
- **Regels:** de bron is de inbox: regels van soort taak voor Service op een werkitem, van de laatste 12 uur (`werk/push.mjs:27-31`); de inbox meldt nooit wie het zelf deed (`werk/push.mjs:4`). Niet in de stille uren (`werk/push.mjs:26`). Hooguit 50 per ronde en één push per inboxregel, vastgelegd voor de verzending (`werk/push.mjs:31`, `werk/push.mjs:35-36`). Vlak ervoor opnieuw: de schakelaar, het ticket open en nog op zijn naam en zijn toestellen (`werk/push.mjs:38-44`). Nooit een titel of klantnaam (`werk/push.mjs:5`, `werk/push.mjs:18`). Een verlopen toestel wordt gemarkeerd (`werk/push.mjs:49-50`). De stand per inboxregel: aangenomen, onbekend, verlopen, mislukt of vervallen (`werk/push.mjs:53`).
- **Gegevens:** leest `inbox`, `push_toestel`, `app_users`, `werkitem`; schrijft `werk_push`, `push_toestel`.
- **Toets:** `werk/toets-b.mjs` (push: schaduw en aan, nooit bij eigen toewijzing).
- **Zekerheid:** `[gecontroleerd]`; `stuurPush` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkPushRonde`, `werkPushStand`, `werkPushRegel` | `werk/push.mjs:21`, `werk/push.mjs:17`, `werk/push.mjs:18` |
| taak | `server.mjs:2136` |
