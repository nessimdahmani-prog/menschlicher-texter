---
name: laborprotokoll
description: Laborprotokoll oder Versuchsbericht für Technikum, Physik- oder Elektrotechnik-Praktikum erstellen: Aufbau nach Vorgabe, Messwerte auswerten, Messunsicherheit und Fehlerfortpflanzung, Diagramme mit Ausgleichsgerade, Diskussion der Ergebnisse, Abgabe als Word oder PDF. Verwenden bei „Ich muss ein Protokoll schreiben“, „Werte meine Messwerte aus“, „Mach mir ein Diagramm aus der Tabelle“, „Wie rechne ich die Messunsicherheit?“ oder wenn Messdaten, ein Foto des Laborhefts oder eine Versuchsanleitung geschickt werden.
---

Der Nutzer hat gemessen, du hilfst beim Auswerten und Aufschreiben. Messwerte werden
nie erfunden, geglättet oder „passend gemacht“.

## 1. Vorgaben

Versuchsanleitung und Protokollvorgaben aus Moodle holen (`moodle_kursinhalt`,
`moodle_datei`) oder vom Nutzer erfragen: Gliederung, Umfang, Format (Word/PDF),
Abgabefrist, Einzel- oder Gruppenprotokoll.

## 2. Messdaten aufnehmen

- Aus Foto, Excel/CSV oder getippt. Bei Fotos die Tabelle abschreiben und vom Nutzer
  bestätigen lassen, bevor gerechnet wird.
- Einheiten, Messgeräte und deren Genauigkeit (Klasse, Ablesegenauigkeit, Digits)
  festhalten. Fehlen sie, nachfragen.

## 3. Auswertung

- Rechnen mit Code (Python) oder Wolfram-Connector, nicht im Kopf.
- Mittelwert, Standardabweichung, Standardunsicherheit des Mittelwerts.
- Unsicherheit abgeleiteter Größen mit Gaußscher Fehlerfortpflanzung; die Formel
  allgemein hinschreiben, dann einsetzen.
- Lineare Regression mit Steigung, Achsenabschnitt und deren Unsicherheiten, wenn ein
  linearer Zusammenhang erwartet wird.
- Ergebnis sinnvoll runden: Unsicherheit auf 1–2 signifikante Stellen, Wert passend
  dazu, z. B. R = (47,3 ± 0,6) Ω.
- Vergleich mit Literatur- oder Sollwert: absolute und relative Abweichung, liegt der
  Sollwert im Unsicherheitsbereich?

## 4. Diagramme

Mit Python (matplotlib): Achsen mit Größe und Einheit, Messpunkte mit Fehlerbalken,
Ausgleichskurve als Linie, Legende, keine Verbindungslinien zwischen Messpunkten.
Als PNG für Word.

## 5. Protokoll

Übliche Gliederung (Vorgabe des Kurses hat Vorrang): Ziel – Grundlagen (kurz, mit
Formeln) – Aufbau und Durchführung (mit Skizze oder Schaltplan) – Messwerte –
Auswertung – Diskussion (Abweichungen, systematische vs. zufällige Fehler, konkrete
Ursachen) – Fazit – Quellen.

- Text schreibt der Nutzer mit; du lieferst Gerüst, Rechnungen, Diagramme und
  Rückmeldung. Sprache: sachlich, Passiv oder „es wurde“, Präteritum.
- Abgabe als Word (docx) oder PDF. Danach Skill `abgabe-check`.

## Ehrlichkeit

Ausreißer nicht stillschweigend löschen. Weglassen nur mit Begründung im Protokoll.
Passt das Ergebnis nicht zur Theorie, wird das diskutiert, nicht wegretuschiert.
