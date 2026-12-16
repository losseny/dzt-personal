# Mail: Re: Vragen voor de Paxton-training morgen, route 6.09 in plaats van v7 (Losseny aan Dennie, 11 december 2026)

- **Wat het is:** Losseny laat Dennie weten dat Paxton-support v7 afraadt en 6.09 adviseert, en vraagt zijn akkoord (SH-15).
- **Van / aan / cc:** van Losseny; aan Dennie; cc Jona.
- **Datum en tijd:** vrijdag 11 december 2026, 10:48 (Nederlandse tijd; 09:48 UTC).
- **Waar het origineel staat:** Gmail, draad "Re: Vragen voor de Paxton-training morgen (Net2 v7, migratie, Entry)", thread-id
  `1a25d0800e7e3af5`, bericht `1a26481555d779a6`.
- **Bijlagen:** geen.
- **Geschreven en verstuurd door:** Claude, op verzoek van Losseny ("ik wil dit ook even melden aan dennie", "maak er ik mail
  paxton van", "verstuur maar"). Eerst als concept in Gmail gezet, daarna als antwoord verstuurd en het concept verwijderd.
- **Verwant:** het antwoord van Paxton-support
  ([../../../intern/tools/paxton/mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md](../../../intern/tools/paxton/mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md));
  het dossier [../net2/antwoorden-van-paxton.md](../net2/antwoorden-van-paxton.md) §2o.
- **Waarom het hier staat:** SH-15; Dennie gaf op 10 december 2026 akkoord op v7, dit is de nieuwe route.

---

> Hoi Dennie,
>
> Paxton-support heeft vanochtend geantwoord. Kort: niet naar v7, wel naar 6.09.
>
> Waarom
> Vanaf v7 vervalt de SDK. CrewBoard praat via de OEM Client Library (SDK) met Net2 en werkt daarom niet meer met v7. De SDK werkt tot en met 6.09. Gevolg: met 6.09 hebben we de Local API van v7 nog niet.
>
> Het pad
> Van 6.00.7619 eerst naar 6.07.13622 (SR3), daarna naar 6.09. De installatiebestanden heeft Paxton gestuurd.
>
> Nog open, ik mail Paxton
> - Net2 Entry: Paxton noemt minimaal firmware 3.0 SR4 bij de nieuwste versies. Geldt dat ook voor 6.09? Zo ja, dan moet Entry eerst in stappen omhoog, liefst ter plaatse, en schuift de update.
> - Of 6.09 op Windows 11 draait. Dat is pas nodig voor de verhuizing naar de nieuwe NUC; vandaag werken we op de oude NUC (Windows 10).
>
> Voor later
> Wil je v7 (en de Local API), dan moeten we IntoAccess vragen of er een versie van CrewBoard is die met v7 werkt.
>
> Ben je akkoord dat we vandaag naar 6.09 gaan in plaats van v7, als Paxton bevestigt dat Entry niet in de weg zit?
>
> Groet,
> Losseny

---

**Gevraagd:** akkoord van Dennie op 6.09 voor 11 december 2026.

## Dennie, 11 december 2026, 10:51 (bericht `1a26483f8cd8af2f`, aan Losseny, cc Jona)

> Hebben we crewboard nodig?

(Handtekening en citaat weggelaten.) Geen akkoord en geen afwijzing; eerst de vraag of CrewBoard nodig is.

## Losseny, 11 december 2026, 11:17 (bericht `1a2649bb7cd5fed5`, aan Dennie, cc Jona)

Geschreven door Claude als concept; Losseny liet de zin over Entry herschrijven ("ook moeten we entry gaan updaten en dan
de context erbij") en de slotzin "Dus vandaag 6.09, of vandaag niet updaten." weghalen; verstuurd na "verstuur maar".

> Hoi Dennie,
>
> Dat weet ik nog niet. De dienst Net2 CrewBoard draait op de oude NUC en start automatisch, maar of de bemanning CrewBoard echt gebruikt, kan alleen de boot zeggen. Ik vraag het aan de ETO in de groep.
>
> Ook moeten we voor v7 Entry gaan updaten. Volgens Paxton moet de firmware van Entry bij de nieuwste Net2-versies minimaal op 3.0 SR4 zitten. Welke firmware er nu in de apparaten zit, weten we nog niet. Op de server staat de Entry Configuration Utility 2.18, en Paxton noemt dat "een hele oude firmware versie". Updaten gaat in vaste stappen die je niet mag overslaan (2.19, 2.21, 3.0 SR5, 3.1 SR1, dan de nieuwste). Bij elke stap kan een apparaat defect raken, en Paxton raadt aan het ter plaatse te doen. Of dit ook voor 6.09 geldt, heb ik Paxton gevraagd.
>
> Groet,
> Losseny

**Toezegging Losseny:** de ETO in de WhatsApp-groep vragen of de bemanning CrewBoard gebruikt (SH-19).

## Dennie, 11 december 2026, 11:39 (bericht `1a264afc2264b6fb`, aan Losseny, cc Jona)

> Hey,
>
> Kan je defect defineren? Kwestie van factory reset? Lijkt me wel.
> Risico's met de CTO doornemen, miss in een call.
> Als hij factory reset kan doen als er iets is, dan top.
>
> Ze liggen in USA dus als t niet online komt, dan moet iemand erheen.
>
> Leg ze goed het risico uit, maar ook weer niet alsof we een operatie gaan
> doen met patienten.

(Handtekening en citaat weggelaten.) **Gevraagd** (Dennie aan Losseny): "defect" definiëren; de risico's van een
Entry-update met de CTO doornemen, misschien in een call. Nog geen akkoord op 6.09. Losseny vroeg Paxton om 11:50 naar herstel
(PX-5).

## Losseny, 11 december 2026, 11:52 (bericht `1a264bd904850e47`, aan Dennie, cc Jona)

Geschreven door Claude als concept, verstuurd na "verstuur maar". Kern: Paxton (11:33) zegt dat de Entry-eis ook voor 6.09
geldt; "defect" heeft Paxton nog niet gedefinieerd (gevraagd 11:50); plan: om 13:30 de Entry-firmware aflezen; bij 3.0 SR4
of hoger vandaag naar 6.09, anders vandaag geen update en een call met de CTO. Volledige tekst in Gmail.

## Dennie, 11 december 2026, 11:56 (bericht `1a264bf0d9c1afe2`, aan Losseny, cc Jona)

> Sounds good to me. Zet alle installatie bestanden wel klaar :)

(Handtekening en citaat weggelaten.) **Akkoord Dennie** op het plan van 11:52 en daarmee op 6.09 (SH-15).

