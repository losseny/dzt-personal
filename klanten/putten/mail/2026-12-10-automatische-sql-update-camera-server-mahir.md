# Mail: Automatische SQL-update camera server IJzer en Schroothandel Putten (10 december 2026)

- **Wat het is:** een mail van Mahir aan de IT-partner van de klant (Expertize) over een automatische update van SQL Server
  die 's nachts de opnames van alle camera's stillegde, met drie vragen over het updatebeleid.
- **Van / aan / cc:** van Mahir Ezmar; aan Nessim (nw@expertize.nl); cc Dennie, Jona, Losseny, vhgit@expertize.nl en Laurens
  Hamstra (Expertize).
- **Datum en tijd:** donderdag 10 december 2026, 10:59 (Nederlandse tijd; in Gmail 09:59 UTC).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Automatische SQL-update camera server IJzer en Schroothandel
  Putten", thread-id `1a25f649a0eb844d`. Een antwoord van Expertize staat niet in de draad (stand 11 december 2026).
- **Bijlagen:** geen.
- **Opgehaald door:** Claude, 11 december 2026, op verzoek van Losseny ("laten we alles vastleggen").
- **Weggelaten:** de handtekening. Verder ongewijzigd.
- **Verwant:** de TeamViewer-update bij Putten ([../../../intern/teamviewer/teamviewer.md](../../../intern/teamviewer/teamviewer.md)).
- **Waarom het hier staat:** nieuwe map voor de klant IJzer en Schroot Putten (11 december 2026, Claude); Losseny staat
  alleen in cc. De melding kwam van de monitoring (Neryx).

---

> Hallo Nessim,
>
> Vannacht om 03:35 heeft SQL Server op de nieuwe camera server bij IJzer en
> Schroot Putten automatisch een beveiligingsupdate geïnstalleerd (KB5133578,
> SQL Server 2022 CU28 GDR). SQL is daarbij een paar minuten gestopt,
> waardoor Milestone de verbinding met de database kwijt was en onze
> monitoring om 03:43 meldde dat alle 33 camera's niet meer opnamen. Alles
> draait inmiddels weer.
>
> Dat de server up-to-date blijft vinden we prima, zeker qua veiligheid.
> Alleen is het voor een camerasysteem onhandig als dit zonder seintje midden
> in de nacht gebeurt.
>
> Daarom een paar vragen:
> 1. Komt deze update via jullie RMM / patchbeleid, of via Windows Update op
> de server zelf?
> 2. Wat is jullie policy voor updates en herstarts op deze server?
> 3. Kunnen we afspreken dat toekomstige updates in een vast
> onderhoudsvenster gebeuren en dat we het van tevoren horen? Dan kunnen wij
> achteraf meteen checken of alle camera's weer opnemen.
>
> Laat maar weten wat voor jullie werkt.
