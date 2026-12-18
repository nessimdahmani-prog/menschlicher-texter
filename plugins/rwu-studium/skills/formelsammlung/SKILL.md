---
name: formelsammlung
description: Kompakte Formelsammlung oder Lernzettel aus den Moodle-Unterlagen eines RWU-Kurses erstellen (Mathematik, Physik, Elektrotechnik, BWL, Wirtschaftsinformatik), z. B. als erlaubtes Hilfsmittel für die Klausur oder zum Wiederholen. Verwenden bei „Mach mir eine Formelsammlung“, „Lernzettel für Physik“, „Fass Kapitel 3 zusammen“ oder „Spickzettel für die Klausur“.
---

## Material

1. Kurs über `moodle_kurse` bestimmen, Gliederung mit `moodle_kursinhalt` holen.
2. Nur die Dateien zu den gewünschten Kapiteln laden (`moodle_datei`). Bei großen Kursen
   erst fragen, welche Kapitel rein sollen, statt alles zu laden.
3. Nur aufnehmen, was im Material steht. Formelzeichen, Einheiten und Bezeichnungen wie im
   Skript. Was du ergänzt, kennzeichnen.

## Aufbau

- Nach Kapiteln des Skripts gegliedert, nicht alphabetisch.
- Pro Formel: Formel, Bedeutung jedes Zeichens mit SI-Einheit, wann sie gilt
  (Voraussetzungen, z. B. „nur bei Gleichstrom“, „nur für kleine Winkel“), Folie/Seite.
- Typische Fehler als eine Zeile darunter, wenn sie im Material oder in Übungen auftauchen
  (Vorzeichenkonvention, Einheit umrechnen).
- Keine Herleitungen, keine Fließtexte. Dicht, aber lesbar.
- Fragt der Nutzer nach einer Seitenbegrenzung (z. B. „ein DIN-A4-Blatt“), sie einhalten
  und sagen, was weggelassen wurde.

## Ausgabe

- Formeln in LaTeX-Schreibweise.
- Als Datei auf Wunsch: PDF (pdf-Skill) zum Ausdrucken, sonst Markdown im Chat.
  Ist der Goodnotes-Connector verbunden, kann der Zettel dort als Dokument angelegt werden.
- Vor der Abgabe jede Formel einmal gegen die Quelle prüfen (Indizes, Exponenten,
  Vorzeichen). Lieber eine Formel weglassen als eine falsche drucken.

## Hinweis

Ob und in welcher Form eine Formelsammlung in der Klausur erlaubt ist, entscheidet der
Kurs. Falls in Moodle dazu etwas steht, nenn es.
