---
name: ki-check
description: Text menschlich schreiben oder überarbeiten und sofort mit mehreren unabhängigen Prüfungen testen, ob er nach KI klingt. Wenn er durchfällt, werden nur die auffälligen Stellen neu geschrieben und erneut geprüft, bis er besteht (höchstens 3 Runden). Verwenden bei „Klingt das nach KI?“, „Check ob man merkt, dass das KI ist“, „Schreib das menschlich und prüf es“, „KI-Detektor“, „humanisieren und testen“ oder wenn ein Text auf KI-Merkmale geprüft werden soll.
---

Schreiben und Prüfen in einer Schleife. Zum Schreiben gelten die Regeln aus
`menschlich-schreiben` bzw. `humanizer`. Dieser Skill ergänzt die Prüfung.

## Ehrlich bleiben

- Kein Detektor ist zuverlässig, auf Deutsch noch weniger. Auch echte Texte von
  Menschen werden als KI markiert. Nie „wird garantiert nicht erkannt“ versprechen.
- Die Prüfungen hier sind Annäherungen: Sie messen, worauf Detektoren und Leser
  anspringen. Ergebnisse als Einschätzung formulieren, nicht als Beweis.
- Inhalt bleibt gleich: keine Fakten, Zahlen, Quellen oder Erlebnisse dazuerfinden,
  um „menschlicher“ zu wirken. Fehlt Persönliches, den Nutzer fragen.
- Bewertete Hochschularbeiten: Wenn der Kurs KI-Nutzung verbietet oder eine
  Kennzeichnung verlangt, hilft dieser Skill nicht dabei, das zu verbergen. Den Text
  verbessern ist in Ordnung; auf die Kennzeichnungspflicht kurz hinweisen.

## Die drei Prüfungen

Jede Prüfung liefert eine Zahl von 0 (unauffällig) bis 100 (auffällig) und die
markierten Sätze.

**A – Stil-Messung (Skript).** `scripts/ki_check.py` mit dem Text ausführen
(`python3 scripts/ki_check.py datei.txt --json` oder Text über stdin mit `-`).
Misst Satzlängen-Variation, gleichförmige Satzlängen, KI-Modewörter (DE/EN),
Gedankenstriche, Dreierlisten, „nicht nur … sondern“, gleiche Satzanfänge,
gleich lange Absätze, Wortvielfalt, Formatierung und Floskeln am Anfang/Ende.
Ist keine Code-Ausführung verfügbar, dieselben Punkte von Hand zählen und das sagen.

**B – Muster-Prüfung.** Den Text Satz für Satz gegen die Merkmalsliste aus
`menschlich-schreiben`/`humanizer` prüfen: aufgeblähte Bedeutung, Werbesprache,
„nicht X, sondern Y“, erzwungene Dreier, Einleitungsfloskeln, Ein-Satz-Schlüsse,
Absicherungen, vage Quellen („Experten sagen“), Fettdruck-Labels, gleicher Rhythmus.
Score = Anteil betroffener Sätze × 100 (auf 100 begrenzt, Schweres doppelt).

**C – Blinder Leser.** Den Text ohne Wissen, wer ihn geschrieben hat, neu lesen:
- In Claude Code: einen Subagenten starten, der **nur den Text** bekommt (keine
  Vorgeschichte) mit dem Auftrag: „Schätze 0–100, wie wahrscheinlich KI-generiert.
  Nenne die Sätze, die am meisten danach klingen, und warum.“
- Sonst: eigenen Entwurf vergessen und als skeptischer Prof/Personaler lesen.
  Gleiche Ausgabe.

**D – optional, echte Detektoren (kostenlos, vom Nutzer selbst):** Nur wenn der
Nutzer es will. Kostenlose Web-Versionen, z. B. GPTZero, ZeroGPT, Scribbr
KI-Detektor, QuillBot AI Detector. Mit Claude in Chrome kann Claude den Text dort im
Browser des Nutzers einfügen und das Ergebnis ablesen; sonst Links nennen und der
Nutzer meldet die Werte. Hinweis: Diese Seiten speichern eingefügte Texte, also
nichts Vertrauliches (Bewerbungsdaten, unveröffentlichte Arbeiten) ohne Zustimmung.
Keine kostenpflichtigen Dienste oder APIs.

## Schleife

1. Text schreiben bzw. überarbeiten (menschlich-schreiben/humanizer). Vorher kurz
   klären: Textart, Empfänger, Ton, Länge; bei vorhandenem Text: Stilprobe des
   Nutzers, falls es eine gibt.
2. A, B und C ausführen.
3. **Bestanden**, wenn A < 25, B < 25 und C < 30. Unter 150 Wörtern zählt A nur halb.
4. Nicht bestanden: **nur** die markierten Sätze und die genannten Muster
   überarbeiten (Satzlängen mischen, Modewörter raus, Floskeln streichen, konkreter
   werden). Den Rest nicht anfassen. Dann zurück zu 2.
5. Höchstens 3 Runden. Danach den besten Stand nehmen und sagen, was noch auffällt
   und was nur der Nutzer selbst ändern kann (eigene Beispiele, eigene Meinung).

## Ausgabe

1. Den fertigen Text.
2. Kurze Tabelle: Runde | A | B | C | was geändert wurde.
3. Die verbleibenden Schwachstellen in 1–3 Sätzen.
4. Falls D gewünscht: Werte der Web-Detektoren mit Hinweis, dass sie sich oft
   widersprechen.

Bei nur „Klingt das nach KI?“ ohne Umschreiben: nur prüfen und berichten, nicht
ungefragt umschreiben.
