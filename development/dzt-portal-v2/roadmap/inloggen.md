# Roadmap: inloggen in v2

> **Status:** uitgesteld (Losseny, 21 december 2026): voor nu on-prem; na zijn voorstel voor Dennie komt de keuze terug
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md). Raakt stap 5 (techniek en opbouw) en het besluit over on-prem
([uitgangspunten.md](uitgangspunten.md), besluit 2).

**Waarom dit bestand bestaat:** Losseny, 21 december 2026: *"en voor securty zat ik aan auth0 te denken. wat vind je daarvan??"*

## Hoe v1 het doet (uit de ontleding)

- **Medewerkers** loggen in via Cloudflare Access; het portaal controleert het bewijs van Cloudflare (module identiteit).
- **Klanten** hebben in Mijn DZT een eigen login met wachtwoord, code-app of passkey, in v1 zelf gebouwd (module klantportaal).
- **De eigenaar** is een e-mailadres dat hard in de code staat, met een tweede slot (module identiteit).
- **Systemen:** een Neryx-box heeft een sleutel per project; de koppeling met Claude heeft een eigen account.
- 73 knelpunten gaan over rechten, toegang en privacy en 22 over de eigenaar als enige uitgangspunt
  ([knelpunten-v1/themas.md](knelpunten-v1/themas.md)).

## Wie er in v2 moet kunnen inloggen

Uit [eisen.md](eisen.md) en [assistent.md](assistent.md): het team, de klant in Mijn DZT, Neryx (een sleutel per box) en de agents (met
rechten per rol).

## Advies van Claude (voorstel, 21 december 2026)

**De gedachte is goed, het product past slecht bij on-prem.**

1. **Inloggen niet zelf bouwen is een goede keuze.** V1 bouwde het zelf en dat levert veel knelpunten op. Een bewezen product is ook
   veiliger met een junior in het team ([uitgangspunten.md](uitgangspunten.md), open vraag 8).
2. **Auth0 is een clouddienst.** Dennie schreef op 19 december 2026 dat hij niet afhankelijk wil zijn van de cloud
   ([uitgangspunten.md](uitgangspunten.md), "On-prem"). Met Auth0 kan niemand inloggen als de internetverbinding op kantoor of Auth0
   zelf uitvalt, ook niet via de VPN.
3. **Af te wegen:** een inlogdienst die DZT zelf host en die de standaard OpenID Connect spreekt, zoals Keycloak. Gebruikt v2 alleen die
   standaard, dan is de dienst later te vervangen.
4. **Voor het team** kan inloggen met het Google-account erbij; Dennie noemt Google Workspace als iets dat mogelijk in de cloud blijft.
5. **Wanneer beslissen:** samen met on-prem, na het voorstel van Losseny voor Dennie. Blijft het on-prem, dan een dienst die DZT zelf
   host; wordt het toch cloud, dan is Auth0 de makkelijkste weg.

**Niet nagezocht:** wat Auth0, Keycloak en andere diensten nu kosten en kunnen. Dat hoort bij het onderzoek in stap 5; dit advies komt
uit algemene kennis en is niet gecontroleerd.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Een clouddienst (Auth0) of een dienst die DZT zelf host? | Losseny | *"voor nu houden we on prem en na mijn voorstel komen we hier op terug"* (21 december 2026) |
| 2 | Loggen medewerkers in met hun Google-account? | Losseny | |
| 3 | Houdt de klant in Mijn DZT de keuze uit wachtwoord, code-app en passkey? | Losseny | |

## Logboek

- **21 december 2026** (Losseny vroeg om een mening over Auth0; Claude schreef): eerste versie.
- **21 december 2026** (besluit Losseny; Claude schreef): de keuze uitgesteld tot na het voorstel over on-prem.
