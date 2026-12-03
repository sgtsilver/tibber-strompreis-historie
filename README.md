# Tibber Strompreise im Verlauf

Stundenpreise eines Tibber-Stromtarifs in Hamburg vom 23. Mär 2024 bis 3. Dez 2026 (22.554 Stunden in 34 Monaten), ausgewertet als niedrigster Preis, Median und höchster Preis je Monat sowie als Tagesverlauf innerhalb jedes Monats. Alle Preise in €/kWh.

> **Abrechnung:** monatlich dynamisch, ohne Tibber Pulse. Für die Rechnung zählt laut Tibber-Rechnung der mit dem Verbrauch gewichtete Monatsdurchschnitt des Börsenpreises, nicht der einzelne Stunden- oder Viertelstundenpreis. Die Stundenwerte zeigen, wie sich der Preis innerhalb des Monats bewegt hat.

![Niedrigster Preis, Median und höchster Preis je Monat](diagramme/uebersicht.svg)

## Ergebnisse

- Niedrigster Preis in einer Stunde: **−0,370 €/kWh** am 1. Mai 2026, 13:00 Uhr.
- Höchster Preis in einer Stunde: **2,996 €/kWh** am 26. Jun 2024, 06:00 Uhr (siehe Hinweis zu Ausreißern).
- Median aller Stunden: **0,353 €/kWh**, Durchschnitt 0,354 €/kWh.
- 12 Stunden hatten einen negativen Stundenmittelwert.

## Monatswerte

| Monat | Niedrigster | Median | Durchschnitt | Höchster | Tage mit Daten |
|---|---:|---:|---:|---:|---:|
| März 2024 | 0,225 | 0,301 | 0,292 | 0,433 | 9 von 31 |
| April 2024 | 0,151 | 0,309 | 0,300 | 0,471 | 30 von 30 |
| Mai 2024 | 0,067 | 0,321 | 0,308 | 0,492 | 31 von 31 |
| Juni 2024 | 0,133 | 0,323 | 0,330 | 2,996 | 30 von 30 |
| Juli 2024 | 0,140 | 0,320 | 0,309 | 0,534 | 31 von 31 |
| August 2024 | 0,157 | 0,334 | 0,326 | 0,572 | 31 von 31 |
| September 2024 | 0,200 | 0,328 | 0,321 | 1,009 | 29 von 30 |
| Oktober 2024 | 0,209 | 0,330 | 0,331 | 0,568 | 31 von 31 |
| November 2024 | 0,226 | 0,352 | 0,355 | 1,204 | 23 von 30 |
| Dezember 2024 | 0,226 | 0,345 | 0,357 | 1,342 | 30 von 31 |
| Januar 2025 | 0,229 | 0,387 | 0,386 | 0,944 | 31 von 31 |
| Februar 2025 | 0,294 | 0,401 | 0,403 | 0,606 | 28 von 28 |
| März 2025 | 0,219 | 0,377 | 0,365 | 0,545 | 28 von 31 |
| April 2025 | 0,096 | 0,355 | 0,343 | 0,563 | 30 von 30 |
| Mai 2025 | −0,048 | 0,351 | 0,330 | 0,523 | 31 von 31 |
| Juni 2025 | 0,132 | 0,340 | 0,325 | 0,544 | 26 von 30 |
| Juli 2025 | 0,247 | 0,360 | 0,352 | 0,433 | 29 von 31 |
| August 2025 | 0,177 | 0,355 | 0,342 | 0,588 | 31 von 31 |
| September 2025 | 0,186 | 0,352 | 0,349 | 0,742 | 30 von 30 |
| Oktober 2025 | 0,244 | 0,355 | 0,351 | 0,855 | 31 von 31 |
| November 2025 | 0,255 | 0,361 | 0,371 | 0,726 | 30 von 30 |
| Dezember 2025 | 0,254 | 0,357 | 0,361 | 0,676 | 31 von 31 |
| Januar 2026 | 0,225 | 0,350 | 0,356 | 0,652 | 31 von 31 |
| Februar 2026 | 0,224 | 0,337 | 0,333 | 0,514 | 26 von 28 |
| März 2026 | 0,209 | 0,354 | 0,347 | 0,736 | 27 von 31 |
| April 2026 | −0,346 | 0,345 | 0,319 | 0,574 | 30 von 30 |
| Mai 2026 | −0,370 | 0,363 | 0,341 | 0,782 | 31 von 31 |
| Juni 2026 | 0,162 | 0,359 | 0,355 | 1,114 | 30 von 30 |
| Juli 2026 | 0,207 | 0,370 | 0,350 | 0,644 | 31 von 31 |
| August 2026 | 0,203 | 0,398 | 0,376 | 0,805 | 31 von 31 |
| September 2026 | 0,202 | 0,414 | 0,397 | 1,105 | 30 von 30 |
| Oktober 2026 | 0,225 | 0,432 | 0,426 | 0,908 | 31 von 31 |
| November 2026 | 0,318 | 0,494 | 0,507 | 1,002 | 30 von 30 |
| Dezember 2026 | 0,426 | 0,503 | 0,604 | 1,408 | 3 von 31 |

## Was im Preis steckt

Der Tibber-Preis ist ein Bruttopreis pro kWh. Er setzt sich zusammen aus Energie (Börsenpreis und Beschaffungskosten), dem Hamburger Netzentgelt, der Konzessionsabgabe, den bundesweiten Umlagen, der Stromsteuer und 19 % Mehrwertsteuer.

![Zusammensetzung des Monatsdurchschnitts](diagramme/zusammensetzung.svg)

| Bestandteil (netto, ct/kWh) | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| Netzentgelt Hamburg, Arbeitspreis | 11,340 | 12,110 | 9,700 |
| Konzessionsabgabe | 2,390 | 2,390 | 2,390 |
| KWKG-Umlage | 0,275 | 0,277 | 0,446 |
| Offshore-Netzumlage | 0,656 | 0,816 | 0,941 |
| § 19 StromNEV-Umlage, ab 2025 Aufschlag für besondere Netznutzung | 0,643 | 1,558 | 1,559 |
| Stromsteuer | 2,050 | 2,050 | 2,050 |
| **Summe der festen Bestandteile** | 17,354 | 19,201 | 17,086 |
| Mehrwertsteuer | 19 % | 19 % | 19 % |
| Netz-Grundpreis (fester Jahresbetrag, nicht im kWh-Preis) | 60,00 € | 72,00 € | 72,00 € |

Netz, Abgaben und Steuern machen je nach Monat 50 bis 75 % des Monatsdurchschnitts aus.

| Monat | Durchschnitt | Energie | Netzentgelt | Konzessionsabgabe | Umlagen | Stromsteuer | Mehrwertsteuer |
|---|---:|---:|---:|---:|---:|---:|---:|
| März 2024 | 0,292 | 0,072 | 0,113 | 0,024 | 0,016 | 0,021 | 0,047 |
| April 2024 | 0,300 | 0,079 | 0,113 | 0,024 | 0,016 | 0,021 | 0,048 |
| Mai 2024 | 0,308 | 0,085 | 0,113 | 0,024 | 0,016 | 0,021 | 0,049 |
| Juni 2024 | 0,330 | 0,104 | 0,113 | 0,024 | 0,016 | 0,021 | 0,053 |
| Juli 2024 | 0,309 | 0,086 | 0,113 | 0,024 | 0,016 | 0,021 | 0,049 |
| August 2024 | 0,326 | 0,100 | 0,113 | 0,024 | 0,016 | 0,021 | 0,052 |
| September 2024 | 0,321 | 0,096 | 0,113 | 0,024 | 0,016 | 0,021 | 0,051 |
| Oktober 2024 | 0,331 | 0,104 | 0,113 | 0,024 | 0,016 | 0,021 | 0,053 |
| November 2024 | 0,355 | 0,125 | 0,113 | 0,024 | 0,016 | 0,021 | 0,057 |
| Dezember 2024 | 0,357 | 0,127 | 0,113 | 0,024 | 0,016 | 0,021 | 0,057 |
| Januar 2025 | 0,386 | 0,132 | 0,121 | 0,024 | 0,027 | 0,021 | 0,062 |
| Februar 2025 | 0,403 | 0,147 | 0,121 | 0,024 | 0,027 | 0,021 | 0,064 |
| März 2025 | 0,365 | 0,115 | 0,121 | 0,024 | 0,027 | 0,021 | 0,058 |
| April 2025 | 0,343 | 0,096 | 0,121 | 0,024 | 0,027 | 0,021 | 0,055 |
| Mai 2025 | 0,330 | 0,085 | 0,121 | 0,024 | 0,027 | 0,021 | 0,053 |
| Juni 2025 | 0,325 | 0,081 | 0,121 | 0,024 | 0,027 | 0,021 | 0,052 |
| Juli 2025 | 0,352 | 0,104 | 0,121 | 0,024 | 0,027 | 0,021 | 0,056 |
| August 2025 | 0,342 | 0,095 | 0,121 | 0,024 | 0,027 | 0,021 | 0,055 |
| September 2025 | 0,349 | 0,102 | 0,121 | 0,024 | 0,027 | 0,021 | 0,056 |
| Oktober 2025 | 0,351 | 0,103 | 0,121 | 0,024 | 0,027 | 0,021 | 0,056 |
| November 2025 | 0,371 | 0,120 | 0,121 | 0,024 | 0,027 | 0,021 | 0,059 |
| Dezember 2025 | 0,361 | 0,112 | 0,121 | 0,024 | 0,027 | 0,021 | 0,058 |
| Januar 2026 | 0,356 | 0,129 | 0,097 | 0,024 | 0,029 | 0,021 | 0,057 |
| Februar 2026 | 0,333 | 0,109 | 0,097 | 0,024 | 0,029 | 0,021 | 0,053 |
| März 2026 | 0,347 | 0,121 | 0,097 | 0,024 | 0,029 | 0,021 | 0,055 |
| April 2026 | 0,319 | 0,097 | 0,097 | 0,024 | 0,029 | 0,021 | 0,051 |
| Mai 2026 | 0,341 | 0,116 | 0,097 | 0,024 | 0,029 | 0,021 | 0,054 |
| Juni 2026 | 0,355 | 0,128 | 0,097 | 0,024 | 0,029 | 0,021 | 0,057 |
| Juli 2026 | 0,350 | 0,124 | 0,097 | 0,024 | 0,029 | 0,021 | 0,056 |
| August 2026 | 0,376 | 0,145 | 0,097 | 0,024 | 0,029 | 0,021 | 0,060 |
| September 2026 | 0,397 | 0,163 | 0,097 | 0,024 | 0,029 | 0,021 | 0,063 |
| Oktober 2026 | 0,426 | 0,187 | 0,097 | 0,024 | 0,029 | 0,021 | 0,068 |
| November 2026 | 0,507 | 0,255 | 0,097 | 0,024 | 0,029 | 0,021 | 0,081 |
| Dezember 2026 | 0,604 | 0,337 | 0,097 | 0,024 | 0,029 | 0,021 | 0,096 |

Rechenweg: Mehrwertsteuer = Preis × 19/119. Netzentgelt, Konzessionsabgabe, Umlagen und Stromsteuer sind die Nettosätze aus der Tabelle. Die Energie ist der verbleibende Rest. Die Aufteilung ist eine Rechnung mit veröffentlichten Sätzen, keine Angabe von Tibber. Werte in €/kWh.

Feste Beträge, also die Tibber-Grundgebühr (laut Rechnungen ab Mai 2024 5,03 € netto im Monat), der Netz-Grundpreis und der Messstellenbetrieb, stecken nicht im Preis pro kWh.

Gegenprobe mit dem öffentlichen Day-Ahead-Börsenpreis ([Energy-Charts](https://www.energy-charts.info/), Gebotszone DE-LU) für jede Stunde: Preis ÷ 1,19 minus alle festen Bestandteile minus Börsenpreis ergibt einen Rest. Vom 20. April 2024 bis 3. Dezember 2026 liegt dieser Rest in 21.286 von 21.906 Stunden (97 %) zwischen 1,71 und 1,91 ct/kWh netto; sein Monatsmedian liegt von Mai 2024 bis Dezember 2026 in jedem Monat zwischen 1,806 und 1,810 ct/kWh, obwohl sich Netzentgelt und Umlagen jedes Jahr geändert haben. Die Änderungen der Sätze von Jahr zu Jahr finden sich damit genau im Preis wieder. Das gilt auch für die Stromsteuer: Eine Senkung im Jahr 2026 hätte den Rest 2026 um den Senkungsbetrag erhöht; er ist gleich geblieben. Vom 23. März bis 19. April 2024 lag der Rest niedriger, bei 1,55 bis 1,59 ct/kWh (Tagesmediane); für diese Zeit lag keine Rechnung vor, die Ursache des Sprungs am 20. April 2024 ist daher nicht geprüft. Der Rest entspricht den „Weiteren Beschaffungskosten“, die Tibber auf den vorliegenden Rechnungen ab Mai 2024 mit 1,81 ct/kWh netto ausweist.

Abgleich mit Tibber-Rechnungen aus neun Monaten zwischen Mai 2024 und September 2026: Sie weisen dieselben Sätze aus wie die Tabelle, darunter die Stromsteuer von 2,05 ct/kWh auch in allen drei Rechnungen aus 2026. Die Umlage für besondere Netznutzung ist dort auf 1,56 ct/kWh gerundet angegeben. Die Rechnungen selbst sind nicht veröffentlicht.

Quellen der Sätze, Stand 3. Dezember 2026. Eingerechnet sind je Jahr die Sätze, die laut diesen Quellen in dem Jahr gelten; künftige Änderungen sind nicht enthalten.

- Netzentgelt: Preisblätter der Hamburger Energienetze GmbH, gültig ab 1.1.2024, 1.1.2025 und 1.1.2026, Zeile „Arbeitspreis“ für SLP-Kunden in der Niederspannung ([Netzentgelte Stromnetz](https://www.hamburger-energienetze.de/partner/marktpartner/energielieferanten/vertragliche-regelungen-stromnetz/netzentgelte-stromnetz), [Archiv](https://www.hamburger-energienetze.de/partner/marktpartner/energielieferanten/vertragliche-regelungen-stromnetz/netzentgelte-stromnetz/archiv))
- Konzessionsabgabe: [§ 2 KAV](https://www.gesetze-im-internet.de/kav/__2.html), Höchstsatz für Tarifkunden in Gemeinden über 500.000 Einwohner; Lieferungen aus der Niederspannung gelten nach Abs. 7 als Tarifkundenlieferungen. Tibber weist auf den Rechnungen genau diesen Satz aus.
- Offshore-Netzumlage: [Bundesnetzagentur](https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar/O/Offshore-Netzumlage.html)
- § 19 StromNEV-Umlage und Aufschlag für besondere Netznutzung: [Bundesnetzagentur](https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar/P/Par19_StromNEV_Umlage.html)
- KWKG-Umlage: [Bundesnetzagentur](https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar/K/KWKG_Umlage.html), Satz für nicht privilegierte Letztverbräuche
- Stromsteuer: [§ 3 StromStG](https://www.gesetze-im-internet.de/stromstg/__3.html), 20,50 €/MWh (2,05 ct/kWh); dieser Satz gilt für Haushalte im gesamten Zeitraum und auch am 3. Dezember 2026
- Mehrwertsteuer: Regelsatz 19 % (§ 12 Abs. 1 UStG)

## Verlauf innerhalb der Monate

Linie = Tagesmedian, Band = günstigste bis teuerste Stunde des Tages. Jedes Diagramm hat seine eigene senkrechte Skala; ein Dreieck am oberen Rand markiert Werte oberhalb des Diagramms.

<table>
<tr>
<td><img src="diagramme/monat-2024-03.svg" alt="Preisverlauf März 2024" width="100%"></td>
<td><img src="diagramme/monat-2024-04.svg" alt="Preisverlauf April 2024" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2024-05.svg" alt="Preisverlauf Mai 2024" width="100%"></td>
<td><img src="diagramme/monat-2024-06.svg" alt="Preisverlauf Juni 2024" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2024-07.svg" alt="Preisverlauf Juli 2024" width="100%"></td>
<td><img src="diagramme/monat-2024-08.svg" alt="Preisverlauf August 2024" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2024-09.svg" alt="Preisverlauf September 2024" width="100%"></td>
<td><img src="diagramme/monat-2024-10.svg" alt="Preisverlauf Oktober 2024" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2024-11.svg" alt="Preisverlauf November 2024" width="100%"></td>
<td><img src="diagramme/monat-2024-12.svg" alt="Preisverlauf Dezember 2024" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2025-01.svg" alt="Preisverlauf Januar 2025" width="100%"></td>
<td><img src="diagramme/monat-2025-02.svg" alt="Preisverlauf Februar 2025" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2025-03.svg" alt="Preisverlauf März 2025" width="100%"></td>
<td><img src="diagramme/monat-2025-04.svg" alt="Preisverlauf April 2025" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2025-05.svg" alt="Preisverlauf Mai 2025" width="100%"></td>
<td><img src="diagramme/monat-2025-06.svg" alt="Preisverlauf Juni 2025" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2025-07.svg" alt="Preisverlauf Juli 2025" width="100%"></td>
<td><img src="diagramme/monat-2025-08.svg" alt="Preisverlauf August 2025" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2025-09.svg" alt="Preisverlauf September 2025" width="100%"></td>
<td><img src="diagramme/monat-2025-10.svg" alt="Preisverlauf Oktober 2025" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2025-11.svg" alt="Preisverlauf November 2025" width="100%"></td>
<td><img src="diagramme/monat-2025-12.svg" alt="Preisverlauf Dezember 2025" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2026-01.svg" alt="Preisverlauf Januar 2026" width="100%"></td>
<td><img src="diagramme/monat-2026-02.svg" alt="Preisverlauf Februar 2026" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2026-03.svg" alt="Preisverlauf März 2026" width="100%"></td>
<td><img src="diagramme/monat-2026-04.svg" alt="Preisverlauf April 2026" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2026-05.svg" alt="Preisverlauf Mai 2026" width="100%"></td>
<td><img src="diagramme/monat-2026-06.svg" alt="Preisverlauf Juni 2026" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2026-07.svg" alt="Preisverlauf Juli 2026" width="100%"></td>
<td><img src="diagramme/monat-2026-08.svg" alt="Preisverlauf August 2026" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2026-09.svg" alt="Preisverlauf September 2026" width="100%"></td>
<td><img src="diagramme/monat-2026-10.svg" alt="Preisverlauf Oktober 2026" width="100%"></td>
</tr>
<tr>
<td><img src="diagramme/monat-2026-11.svg" alt="Preisverlauf November 2026" width="100%"></td>
<td><img src="diagramme/monat-2026-12.svg" alt="Preisverlauf Dezember 2026" width="100%"></td>
</tr>
</table>

## Interaktive Ansicht

`index.html` zeigt dieselben Diagramme mit Mausanzeige, Tastaturbedienung und umschaltbarer Skala (eigene Skala je Monat oder gleiche Skala für alle). Die Datei braucht keinen Server: einfach im Browser öffnen.

## Methode und Hinweise

- Datengrundlage sind die stündlichen Mittel-, Minimal- und Maximalwerte des Tibber-Preises. „Niedrigster“ und „Höchster“ sind der günstigste und der teuerste Einzelpreis innerhalb einer Stunde. Der Median wird über die Stundenmittelwerte des Monats gebildet; jede erfasste Stunde zählt einmal.
- Vollständigkeit: 22.554 von 23.635 möglichen Stunden sind vorhanden (4,6 % fehlen). Für 962 von 986 Tagen liegen Stundenwerte vor. Der März 2024 beginnt am 23., der Dezember 2026 endet am 3.; beide Monate sind unvollständig. Monate mit weniger als 80 % der Tage sind im Übersichtsdiagramm mit einem hohlen Punkt markiert.
- Der Juni 2024 enthält den höchsten Wert, 2,996 €/kWh um 06:00 Uhr am 26. Juni, gefolgt von 2,366 um 20:00 Uhr am selben Tag. Die Stundenmittel davor und danach liegen zwischen 0,70 und 1,43. Ursache: Wegen eines technischen Fehlers bei EPEX SPOT am 25. Juni 2024 lief die Day-Ahead-Auktion für den 26. Juni in der Region Zentralwesteuropa (CWE) entkoppelt, als lokale Auktion ohne grenzüberschreitende Kapazität; EPEX SPOT bestätigt, dass die Preise nach den Marktregeln korrekt berechnet wurden ([Pressemitteilung vom 26. Juni 2024](https://www.epexspot.com/sites/default/files/download_center_files/2024-06-26_EPEXSPOT_Statement%20on%20partial%20decoupling_Final_0.pdf)). Die aufgezeichneten Preise des Tages entsprechen einem Börsenpreis von bis zu rund 2.330 €/MWh; die [ZfK](https://www.zfk.de/energie/strom/2300-euro-pro-mwh-boersenfehler-laesst-strompreise-hochschiessen) berichtete am selben Tag von zeitweise über 2.300 €/MWh. Energy-Charts zeigt für diesen Tag dagegen 77 bis 134 €/MWh. Tibber rechnet laut Rechnung mit dem EPEX-Day-Ahead-Preis. Die Rechnung für Juni 2024 weist einen Börsenpreis von 8,52 ct/kWh netto aus; das passt zu den aufgezeichneten Preisen (daraus abgeleiteter einfacher Monatsmittelwert 8,55) und nicht zu Energy-Charts (7,29). Die Preise dieses Tages sind demnach in die Abrechnung eingegangen.
- Abgleich mit dem Börsenpreis: Ab dem 20. April 2024 weichen 389 von 21.906 Stunden (1,8 %) um mehr als 0,2 ct/kWh netto vom erwarteten Preis ab: 23 Stunden am 26. Juni 2024 (entkoppelte EPEX-Auktion, siehe oben); 87 Stunden vom 16. bis 22. März 2025, in dieser Zeit blieb der aufgezeichnete Preis einmal 23 Stunden lang bei 0,287 und einmal 66 Stunden lang bei 0,389 €/kWh stehen, während der Börsenpreis zwischen −15 und 280 €/MWh schwankte; 10 Stunden am 1. Oktober 2025, dem ersten Tag mit Viertelstundenpreisen in den Börsendaten; 241 Stunden vom 27. März bis 10. Mai 2026, davon 197 um weniger als 1 ct/kWh; dazu 28 einzelne Stunden. Diese Stunden sind so aufgezeichnet und in allen Werten unverändert enthalten.
- Der Durchschnitt auf dieser Seite ist der einfache Mittelwert aller Stundenpreise des Monats. Abgerechnet wird laut Tibber-Rechnung der mit dem Verbrauch gewichtete Monatsdurchschnitt des Day-Ahead-Börsenpreises; der Preis auf der Rechnung kann deshalb vom Durchschnitt hier abweichen.
- „Letzte vs. erste Woche“ vergleicht den Mittelwert der Tagesmediane der letzten sieben mit dem der ersten sieben Tage des Monats.
- Veröffentlicht sind nur Tages- und Monatswerte, keine Rohdaten und keine Zähler-, Adress- oder Personenangaben. Genannt ist nur die Stadt (Hamburg), weil Hamburger Netzentgelt und Konzessionsabgabe Teil des Preises sind.

## Dateien

- `data/monatlich.csv`, `data/taeglich.csv`, `data/gesamt.csv`: die ausgewerteten Werte (Dezimalpunkt, Preise in €/kWh)
- `data/preisbestandteile.csv`: Netzentgelt, Konzessionsabgabe, Umlagen, Stromsteuer und Mehrwertsteuer je Jahr (ct/kWh netto)
- `diagramme/`: alle Diagramme als SVG
- `index.html`: interaktive Ansicht
- `tools/diagramme_erzeugen.py`: erzeugt `diagramme/` und diese README aus den CSV-Dateien (nur Python-Standardbibliothek)
