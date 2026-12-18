# menschlicher-texter

Claude-Plugin, das Texte natürlich und menschlich schreibt. Es vermeidet typische KI-Merkmale wie
aufgeblasene Formulierungen, gehäufte KI-Wörter, Dreierlisten und Floskeln und prüft jeden Text vor der
Abgabe mit einer Checkliste. Grundlage sind der Wikipedia-Leitfaden „Signs of AI writing“ und
Kobak et al. (Science Advances, 2025). Der Skill greift automatisch, sobald ein Text geschrieben oder
überarbeitet werden soll.

Seit 1.1.0 enthält es auch den Skill `bewerbung` für Anschreiben und Lebenslauf, seit 1.2.0 den Skill `ki-check`: schreibt menschlich, prüft mit drei unabhängigen Tests (Stil-Messung per Skript, Musterprüfung, blinder Leser) und bessert nach, bis der Text besteht.

Installieren in Claude Code:

    /plugin marketplace add nessimdahmani-prog/menschlicher-texter
    /plugin install menschlicher-texter@menschlicher-texter

## Zweites Plugin: rwu-studium

Studienbegleiter für die RWU Hochschule Ravensburg-Weingarten. Setzt einen verbundenen
RWU-Moodle-Connector voraus und bringt drei Skills mit:

- `studien-ueberblick`: offene Aufgaben, Fristen, Termine und neue Ankündigungen aus Moodle
- `klausur-training`: Übungsaufgaben und Probeklausuren aus den eigenen Kursunterlagen, mit gestuften Hinweisen statt fertiger Lösungen
- `abgabe-check`: Hausarbeiten und Referate gegen die Vorgaben des Kurses prüfen (Format, Umfang, Quellen, Sprache)
- `formelsammlung`: Formelsammlungen und Lernzettel aus den Kursunterlagen, Formeln mit Einheiten und Gültigkeitsbereich
- `karteikarten`: Karteikarten aus den Kursunterlagen, Abfrage im Chat, Anki-Export und Lernplan bis zur Klausur
- `rechenweg`: eigene Rechnung (auch als Foto) prüfen und die erste Fehlerstelle finden
- `vorlesung`: Folien, Skript oder Mitschrift als Lernzettel
- `hausarbeit`: Gliederung, kostenlose Quellen, Zitieren, Zeitplan
- `referat`: Aufbau, Folien, Sprechernotizen, Probedurchlauf
- `english-coach`: Englisch korrigieren mit Erklärung und üben
- `laborprotokoll`: Messwerte auswerten, Messunsicherheit, Diagramme, Protokoll
- `studi-finanzen`: Budget, BAföG, Nebenjob, Steuern (aktuelle Zahlen werden nachgeschlagen)
- `uni-orga`: Mails an Profs und Prüfungsamt, Prüfungsan- und -abmeldung, Fristen

    /plugin install rwu-studium@menschlicher-texter

## Drittes Plugin: auto-suche

Sucht Autos nach deinen Kriterien auf mobile.de, AutoScout24 und Kleinanzeigen, öffnet und prüft die
Inserate (Preis gegen Markt, Historie, Modellschwächen, Betrugsmerkmale, laufende Kosten) und gibt eine
Rangliste mit Fragen an den Verkäufer. Nutzt nur kostenlose Wege, am besten mit Claude in Chrome.

    /plugin install auto-suche@menschlicher-texter
