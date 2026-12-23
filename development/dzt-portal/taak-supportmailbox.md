# Taak: supportmailbox `support-inbox@` maken en koppelen aan het portaal

- **Stand:** 23 december 2026, nog niet begonnen.
- **Opdracht van:** Dennie, mail van 19 december 2026, 19:08 ([mail](mail/2026-12-19-supportmail-naar-portaal-linear-opzeggen-dennie.md)): *"Graag zo snel
  mogelijk stap 1, zodat de proefweek kan beginnen."* Hoort bij PRO-1506 in het portaal; nr 63 in [de prioriteiten](../../planning/prioriteiten.md).
- **Besluit Losseny, 23 december 2026:** *"laten we het als taak opslaan in dzt personal. dan pak ik het later op"*. Wachtwoord en 2FA: *"voor nu 1password"*.
- **Opgesteld door:** Claude, 23 december 2026.

## Waarom

Dennie wil Linear opzeggen. Alleen de supportmail loopt nog via Linear, en sinds 17 december 2026 komt daar niets meer van in het portaal. Tot de
mailbox gekoppeld is, zet Jona elke werkdag de echte klantvragen uit Linear met de hand in het portaal.

## Wat eerst nodig is

1. **Beheerrechten in Google Workspace.** Niet bekend of Losseny die heeft. Zo check je het: ga met je DZT-account naar
   [admin.google.com](https://admin.google.com). Kom je in de Admin-console met Gebruikers en Groepen, dan heb je beheerrechten. Je rol staat onder
   Menu, Account, Beheerdersrollen (alleen te zien voor een superbeheerder). Kom je niet in de console, dan vraag je het aan Dennie; hij kan de
   gebruiker ook zelf maken of je de rol geven. Bron: Google, [View role assignments & privileges](https://support.google.com/a/answer/7519580).
2. **Toegang tot 1Password** voor het wachtwoord en de 2FA (besluit Losseny). De keuze van de kluis was op 17 december 2026 nog niet definitief
   (Dennie: voorkeur 1Password Business EU, eerst een proef). [onbekend] of er al een DZT-account in 1Password is.
3. **Waar de tweede stap van 2FA komt.** Het is een gedeelde mailbox: kies een manier die niet aan één telefoon hangt, bijvoorbeeld de
   eenmalige codes in 1Password. Nog te beslissen.
4. **Een extra licentie in Google Workspace.** Een gewone gebruiker kost een licentie. Zie "Kosten".

## Kosten (onderzocht 23 december 2026)

Prijzen per gebruiker per maand, zonder btw, volgens resellers en vergelijkingssites (gecontroleerd door hen in oktober en november 2026; de
officiële prijspagina van Google is leidend):

| Editie | Jaarcontract | Flexibel (per maand opzegbaar) |
|---|---|---|
| Business Starter | EUR 6,80 | EUR 8,10 |
| Business Standard | EUR 13,60 | EUR 16,20 |
| Business Plus | EUR 21,10 | niet gevonden |

[onbekend]: welke editie DZT heeft en of de licentie voor deze mailbox dezelfde editie moet zijn. Na te kijken in de Admin-console onder Facturering.
Dennie vroeg zelf om de gebruiker; geld blijft bij hem (overdracht, 18 december 2026), dus de kosten melden we hem.

Bronnen: [totalworkspace.nl](https://totalworkspace.nl/blog/google-workspace-licenties-prijzen-2026),
[merknu.nl](https://merknu.nl/kosten/google-workspace), [workspaceradar.com](https://workspaceradar.com/google-workspace-pricing).

## Stappen

**Stap 1, de mailbox maken** (Losseny, in Google Admin). Je bereikt: een mailbox die alle supportmail ontvangt.
1. Gebruikers, Nieuwe gebruiker: precies `support-inbox@dztechnologies.nl`. Dit adres staat vast in de configuratie van het portaal
   (`support_mailbox` in `config.json`); een ander adres vraagt een wijziging en een herstart van DZT Uren.
2. Sterk wachtwoord en 2FA; beide in 1Password.
3. Groepen, support@, Leden toevoegen: `support-inbox@`. Het doorsturen naar Linear blijft staan.

**Stap 2, koppelen** (Losseny volgens de mail van Dennie). Je bereikt: het portaal leest de mailbox, in de proefstand.
1. Mail, Instellingen, "Supportmailbox aanwijzen", daarna "Verbind Gmail".
2. Log bij Google in **als support-inbox**, niet als jezelf. Google vraagt om lezen (`gmail.readonly`) en concepten maken (`gmail.compose`); het
   portaal kan voor deze mailbox geen andere rechten vragen en verstuurt nooit [gecontroleerd 21 december 2026 in de code van het portaal,
   `mail/gmail/index.mjs` en `CLAUDE.md` rond regel 2525].
3. Let op: in de mail koppel je via app.dztechnologies.dev; in het stappenplan van Dennie in de code (`docs/werk-fase1-dennie.md`) koppelt Dennie,
   "op de server zelf" (http://127.0.0.1:8096), op 5 januari. Lukt het niet van buiten, stuur Dennie een bericht (dat bood hij aan in de mail).

**Daarna:** Dennie laten weten dat de mailbox er is, zodat de proefweek begint. Jona vergelijkt een week; na Dennies Ja haalt Losseny het
doorsturen naar Linear weg en zet Linear Asks uit (stap 4 en 5 van de mail).

## Logboek

- **23 december 2026** (Losseny besloot; Claude schreef): taak vastgelegd, met de check op beheerrechten en de kosten van een licentie.
