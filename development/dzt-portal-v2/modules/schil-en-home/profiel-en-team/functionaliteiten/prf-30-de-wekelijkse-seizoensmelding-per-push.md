# PRF-30 De wekelijkse seizoensmelding per push

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie dat op zijn toestel aanzette krijgt op maandagochtend één pushmelding met zijn eigen plaats en punten.
- **Stand in v1:** schaduw: achter de flag `seizoen.push`, beginwaarde false, met `seizoen.push.schaduw`, beginwaarde true (`migraties/1087-seizoen-push.sql:15-17`). Met die beginwaarden legt de ronde alleen vast wie een melding zou krijgen en verstuurt hij niets (`seizoen/push.mjs:15`, `seizoen/push.mjs:44`). `[gecontroleerd]`; de stand van de flags in productie is `[onbekend]`.
- **Wie:** mensen uit de eigen kring met een toestel waarop `seizoen` aan staat en dat niet verlopen is (`seizoen/push.mjs:33-35`).
- **Schermen:** geen eigen scherm; de melding opent `URL_SEIZOEN` (`seizoen/push.mjs:14`, `seizoen/push.mjs:51`). Aanzetten per toestel gebeurt in de Uren-app en op de kaart Meldingen op dit toestel van het portaal (zie [koppelingen](../koppelingen.md)).
- **Routes, functie of taak:** geen route; de taak `seizoen-push` (`server.mjs:2122-2126`), soort `regel` (`achtergrond.mjs:47`); `seizoenPushRonde` (`seizoen/push.mjs:27-62`); `seizoenRegel` (`seizoen/push.mjs:20-24`).
- **Regels:** Stand `aan` met `seizoen.push`, `schaduw` met alleen `seizoen.push.schaduw`, anders `uit` (`seizoen/push.mjs:15`, `seizoen/push.mjs:28-29`). Aan zonder VAPID-sleutel doet niets (`seizoen/push.mjs:30`). Alleen op maandag van 08:30 tot 11:00 Nederlandse tijd (`seizoen/push.mjs:32`). Hooguit één per persoon per week: de rij in `seizoen_push` wordt voor het versturen geschreven en wie er al een heeft valt af (`seizoen/push.mjs:35`, `seizoen/push.mjs:42-43`). Wie niet in de stand staat krijgt niets (`seizoen/push.mjs:40-41`). Vlak voor het versturen leest de ronde de schakelaar en de toestellen opnieuw (`seizoen/push.mjs:47-49`). De tekst noemt alleen de eigen plaats en punten, of voor de eigenaar de punten buiten de prijs (`seizoen/push.mjs:20-24`). Een verlopen toestel wordt als verlopen gemarkeerd, een aangenomen melding zet `laatst_ok` (`seizoen/push.mjs:53-54`). De eindstand per persoon komt in `seizoen_push` (`seizoen/push.mjs:57-58`). Het log bevat alleen id's, de week en standen (`server.mjs:2124`).
- **Gegevens:** schrijft `seizoen_push`, `push_toestel`; leest `push_toestel`, `app_users`, `gebruiker`, `feature_flag`, `seizoen_punt`.
- **Toets:** `seizoen/toets.mjs:116`.
- **Zekerheid:** `[gecontroleerd]`; `stuurPush` (`push.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de taak `seizoen-push` | `server.mjs:2122` |
| `seizoenPushRonde`, `seizoenPushStand`, `seizoenRegel` | `seizoen/push.mjs:27`, `seizoen/push.mjs:15`, `seizoen/push.mjs:20` |
| tabel `seizoen_push`, kolom `push_toestel.seizoen`, de twee flags | `migraties/1087-seizoen-push.sql:7`, `migraties/1087-seizoen-push.sql:5`, `migraties/1087-seizoen-push.sql:15` |
