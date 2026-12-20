# Concept: mail aan Dennie dat de nachtelijke back-up van Neryx klaar is

**Wat:** de melding waar Dennie om vroeg (mail van 11 december 2026: *"Laat even weten zodra de eerste geplande nachtelijke run is
gelukt én je hebt getest dat een mislukte of gemiste run een melding naar support@dztechnologies.nl stuurt"*).
**Aan:** Dennie; cc Jona (zoals de thread).
**Thread:** "Neryx: nachtelijke databaseback-up naar DZT-opslag", `1a26508d27a474fa`, antwoord op bericht `1a27f47ae32c2ab5`
(Dennie, 16 december 2026, 15:35).
**Stand:** versie 1, 20 december 2026, niet verstuurd, niet in Gmail. Eerst: Losseny bevestigt dat de drie testmails bij support@ zijn
binnengekomen.
**Bron van de feiten:** [2026-12-18-back-up-naar-r2-inrichten.md](2026-12-18-back-up-naar-r2-inrichten.md).

## Tekst

Hoi Dennie,

De nachtelijke back-up van de Neryx-database loopt nu naar R2 in jouw Cloudflare-account. De bucket staat in de EU en het token mag
alleen in die bucket lezen en schrijven. R2 heb ik aangezet met de kaart die al op het account stond. Een back-up is nu ongeveer
620 MB en we bewaren er acht, dus we blijven ruim binnen de gratis 10 GB.

De geplande runs van 19 en 20 december zijn allebei gelukt. Op 20 december heb ik de back-up uit R2 teruggezet in een aparte
testdatabase, zonder fouten en met alle tabellen terug.

Mislukt een run, dan krijgt support@ een mail met de laatste regels uit het logboek. Daarnaast kijkt de server elke ochtend of er
een back-up van de afgelopen nacht in R2 staat. Staat die er niet, of kan hij R2 niet lezen, dan gaat er ook een mail. Allebei heb ik
getest met een run die expres mislukte en met een gemiste run. Wat dit niet afvangt, is een server die helemaal uitvalt, want dan
draait de controle ook niet. Daarvoor is een controle van buiten nodig, bijvoorbeeld een dienst die elke nacht een seintje verwacht.
Dat kunnen we later oppakken als je dat wilt.

Het token en de herstelsleutel staan nog niet in 1Password, omdat de kluis nog niet rond is. Het token staat alleen op de server en
de herstelsleutel alleen op mijn Mac. Zodra de kluis er is, zet ik ze daarin.

Groet,
Losseny

## Logboek

- **20 december 2026** (Claude schreef, met de skill `schrijf-mail`): versie 1.
