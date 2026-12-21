# Opbouw: de voorkant

> **Status:** besloten (Losseny, 21 december 2026: *"akkoord"* op het voorstel van Claude)
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [opbouw.md](opbouw.md), stap 5 van het plan van aanpak.

**Waarom dit bestand bestaat:** v2 krijgt drie portalen op één kern ([../drie-portalen.md](../drie-portalen.md)). De code template
legt vast hoe die drie samen in één project staan.

## Het voorstel

**Eén Angular-project met drie toepassingen en gedeelde bibliotheken.**

```
projects/
  algemeen/               het portaal voor het team
  mijn-dzt/               het portaal voor de klant
  ontwikkeling/           het ontwikkelportaal
  ui/                     gedeelde bouwstenen: atoms, molecules, organisms, templates
  kern/                   de aanroepen naar de achterkant, inloggen, rechten, fouten, datums
  <module>/               per module de pagina's (uren, klanten, service, ...)
```

| Keuze | Voorstel | Waar het vandaan komt |
|---|---|---|
| Drie toepassingen | Elk een eigen adres, eigen menu en eigen bouwsel, zodat Mijn DZT nooit code van het team bevat | Besluit van 21 december 2026 |
| Bouwstenen | De vijf lagen uit `pitaqueen-frontend-v4`: atoms, molecules, organisms, templates, pages | [wat-losseny-al-bouwde.md](wat-losseny-al-bouwde.md) |
| Pagina's per module | Een bibliotheek per module die pas laadt als je hem opent, zoals `loadChildren` in het voorbeeld | In v1 staan de schermen van bijna elk domein in één bestand van 10.624 regels |
| Aanroepen naar de achterkant | Gemaakt uit de beschrijving van de API, niet met de hand. Met NestJS kunnen voorkant en achterkant ook rechtstreeks dezelfde typen en regels voor invoer delen | [achterkant.md](achterkant.md); [../techniekkeuze.md](../techniekkeuze.md) |
| Rechten in het scherm | Het scherm vraagt de achterkant wat de gebruiker mag en toont of verbergt daarop; de achterkant beslist | In v1 keurt het scherm soms anders dan de server (thema "Dezelfde regel op meer plekken", 80 knelpunten) |
| Datums | Luxon, zoals in het voorbeeld | |

## Twijfelgevallen

Besloten op 21 december 2026 (*"akkoord"*): bij elke vraag geldt wat Claude zou doen.

| # | Vraag | Besloten |
|---|---|---|
| 1 | De stijl: Angular Material met Tailwind zoals in het voorbeeld, of de huisstijl van DZT (`dzt-style`) als basis? | De huisstijl als basis voor kleuren, letters en maten; Angular Material voor de werking van onderdelen (tabellen, vensters, formulieren). Niet nagezocht hoe `dzt-style` nu is opgebouwd |
| 2 | Offline: v1 heeft het voor de Uren-app, Werk, Home en Learning. Zit het in de template? | Niet in de template; als eigen feature bij de module die het nodig heeft |
| 3 | De losse schermen (het kantoorscherm, de pagina's voor een klant zonder inlog zoals een offertelink): een vierde toepassing of onderdeel van een van de drie? | Het kantoorscherm bij algemeen; de pagina's zonder inlog bij Mijn DZT |
