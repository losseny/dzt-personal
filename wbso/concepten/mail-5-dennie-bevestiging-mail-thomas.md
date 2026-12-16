# Mail 5 (concept): aan Dennie, de mail aan Thomas ter bevestiging

- **Wat het is:** een concept voor een mail aan Dennie waarin hij de mail aan Thomas van SubVice te zien krijgt voordat
  die wordt verstuurd. ~~**Niet verstuurd.**~~ **Verstuurd op 6 december 2026** aan Dennie, vanuit het Gmail-concept, door Claude op
  verzoek van Losseny (*"ja verstuur de mail naar dennie"*). Geschreven door Claude in de naam van Losseny, op 6 december 2026.
- **Aanleiding:** Losseny, 6 december 2026: *"laten we het opstellen voor dennie voor bevestiging voordat we het versturen
  naar thomas"*.
- **Waar het een antwoord op is:** de mail van Dennie van 6 december 2026, 10:23 (roadmap, bron B45). Het concept staat als
  antwoord in die draad.
- **Aangevuld op 6 december 2026** (Losseny, in vier rondes: zijn zorg dat doorwerken aan het prototype vooral "gaten dichen
  en pleisters plakken" wordt; *"het is niet dat ik wil dat we v2 gaan doen maar meer dat ik mijn zorgen maakt en vraag wat
  zijn ideeen hier over zijn"*): het stuk "Een zorg die ik met je wil bespreken". De richting aan het eind (v1 bevriezen,
  ernaast bouwen in een v2, bijvoorbeeld op de box) is een idee van Claude dat Losseny heeft overgenomen als "één richting
  die ik zie"; niets is besloten.
- **Vóór het versturen zelf doen:** nagaan of de drie regels over wat je al hebt gedaan kloppen op het moment van versturen
  (de branch is samengevoegd; pushen moet je zelf nog doen), en of je achter de twee vragen aan Dennie staat.

---

**Aan:** Dennie
**Onderwerp:** Re: WBSO en de Neryx-roadmap: drie dingen om samen te beslissen

Hoi Dennie,

Dank voor je snelle antwoorden. De vijf vraagstukken en één planning voor 2027 zijn helder.

Waar ik sta met wat je vroeg:

- De branch `verwerking-dennie-6dec` is samengevoegd met `main`. Ik heb er je mail en de gevolgen voor de tien knelpunten
  bij vastgelegd (hoofdstuk 13 van het overleg).
- De nieuwe PDF's lees ik nog na, vooral de tekst van T4 en T5 en het stuk over de box.
- De back-up en het Cloudflare-account pak ik deze week op, in de volgorde die je noemde.

Hieronder de mail die ik aan Thomas wil sturen, met jou in cc. Wil je hem bevestigen voordat hij weggaat?

Twee vragen daarbij:

1. Ik zet de roadmap er nu niet bij en schrijf dat hij deze week volgt. Stuur jij hem na, of doe ik dat nadat ik hem heb
   nagelezen?
2. Arjan zat in de draad met Thomas. Zet ik hem ook in cc?

**Een zorg die ik met je wil bespreken**

We hebben nu in kaart wat het prototype mist en waar Neryx heen moet. Daardoor zie ik ook een risico voor 2027, en ik wil
weten hoe jij ertegenaan kijkt.

Het onderzoek aan de vijf vraagstukken gaat tot wijzigingen in Neryx leiden. Wat we in v1 vonden, zit diep en hangt aan
elkaar: twee meldingspaden die dezelfde storing verschillend beoordelen, achtergrondtaken zonder toezicht, een herstelmotor
die in productie nooit is geladen. In zulke code kan een wijziging op de ene plek iets breken op een andere plek. Dat moet
dan gerepareerd worden, en die reparatie kan weer ergens anders iets breken, of vragen om een verandering elders, door de
manier waarop het nu geschreven is. Na elke reparatie moeten we bovendien opnieuw testen of alles weer werkt zoals eerst.

Ik ben bang dat we dan vooral gaten dichten en pleisters plakken. Dat kost meer tijd dan we nu denken. Die tijd is niet te
plannen, gaat af van de 20 uur per week, en is geen onderzoek voor de WBSO.

Het raakt ook het onderzoek zelf. Een proef moet aantonen dat een nieuw onderdeel werkt. Als de basis eronder niet stabiel
is en een meting klopt niet, dan weten we niet of het aan het nieuwe onderdeel ligt of aan v1. En slaagt de proef wel, dan
weten we niet of dat blijft gelden na de volgende reparatie.

Eén richting die ik zie: v1 bevriezen op wat er nu draait, met alleen reparaties voor de veiligheid, en de vijf
vraagstukken ernaast bouwen in een v2, bijvoorbeeld op de box. Het gewone werk dat op de lijst staat, is in een schone v2
met Claude ook makkelijker en sneller in te bouwen dan in v1. Maar dit botst wel met "v1 uitbouwen met updates via de
lucht", en ik zeg hiermee niet dat het zo moet. Ik wil het met je bespreken voordat we starten: hoe zie jij dit, en hoe wil jij dat we
hiermee omgaan?

---

Dag Thomas,

Dank voor je mail van 2 december. Dennie en ik hebben de afgelopen dagen de technische vraagstukken voor Neryx nagelopen
en een keuze gemaakt voor 2027. Hieronder waar we staan, en een paar vragen die we graag beantwoord hebben voordat je de
aanvraag schrijft.

**Waar we staan**

Ik heb de technische knelpunten één voor één nagelopen in de code en de documentatie, en langs de handleiding van de
WBSO gelegd. Dennie heeft daarna beslist dat we voor 2027 vijf vraagstukken aanvragen:

1. Gebeurtenissen zonder verlies: één toestand per camera die aantoonbaar klopt, ook na een onderbreking van de
   verbinding met het videomanagementsysteem.
2. Herstel met nameting: vooraf vaststellen wat een herstelactie raakt, en achteraf aantonen dat de actie de oorzaak was
   van het herstel.
3. Bevroren beeld: vaststellen dat het beeld stilstaat terwijl de camera online lijkt.
4. Aantonen dat een camera die op beweging opneemt, ook echt opneemt.
5. Vaststellen dat een service die als draaiend wordt gemeld, ook werkelijk werkt.

De Technology Roadmap voor 2027, met per vraagstuk de probleemstelling, de knelpunten en de testaanpak, sturen we je
deze week. Dennie heeft hem net bijgewerkt en ik lees hem nog na.

Ik werk 20 uur per week aan Neryx. Onze eerste raming voor het onderzoek aan deze vijf is 720 tot 1.280 uur. Dat is een
raming en nog geen begroting.

**Onze vragen**

1. Hoe controleert RVO achteraf, en wat willen ze dan zien? We willen de urenadministratie en de verslaglegging vanaf
   1 januari goed inrichten.
2. Wat gebeurt er als we in 2027 minder uren maken dan we hebben begroot?
3. Kunnen we later in het jaar een vraagstuk of uren toevoegen, als blijkt dat we eraan toekomen? Als dat kan, begroten
   we liever voorzichtig.
4. Een collega loopt nu nog stage en komt naar verwachting in het tweede kwartaal in dienst. Kunnen zijn uren vanaf dat
   moment meetellen, en nemen we dat nu al op of vragen we het later bij?
5. Zijn wij een starter? We hebben nooit eerder WBSO aangevraagd, maar het bedrijf bestaat acht jaar. Wij denken van
   niet; kun je dat bevestigen?
6. Worden de vijf vraagstukken één project of vijf projecten in de aanvraag? Dat bepaalt hoe we de uren bijhouden.

**Planning**

20 december valt op een zondag; wij houden vrijdag 18 december aan als laatste dag. Laat je weten wat je verder van ons
nodig hebt en wanneer?

Met vriendelijke groet,
Losseny Diaby
DZ Technologies

---

Groet,
Losseny
