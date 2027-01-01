# Transkriptionspipeline

**Fähigkeit 1: Transkription handschriftlicher und maschinenschriftlicher Texte des 16. bis 19. Jahrhunderts**

Browser-Prototyp für die KI-gestützte Transkription historischer Archivalien. Eine einzige HTML-Datei, keine Installation.

▶ **Projektseite mit Start-Knopf:** https://simonschmitz3-89.github.io/Transkriptionspipeline/
▶ **Programm direkt:** https://simonschmitz3-89.github.io/Transkriptionspipeline/programm.html
⬇ **Herunterladen:** [`programm.html`](https://github.com/simonschmitz3-89/Transkriptionspipeline/raw/main/programm.html) speichern und doppelklicken.

Beide Wege führen immer zur neuesten Fassung. Der Prototyp wird laufend weiterentwickelt.

## Was sie kann
- PDF, JPEG, PNG oder ganze Ordner per Drag & Drop laden, auf Wunsch nur bestimmte Seiten („1-10“, „1-5, 8“)
- Datenschutzabfrage vor jedem Auftrag mit Laufzeit als Jahr, Zeitraum, Jahrzehnt oder Jahrhundert („1950–1975“, „1950er“, „20. Jh.“): Vorlagen nach dem Grenzjahr (laufendes Jahr − 150, 2027: 1877) oder mit Schutzgründen nur lokal (z. B. LM Studio); nach 1877 (Grenzjahr, laufendes Jahr − 150) Cloud nur mit dokumentierter Selbsterklärung (keine Personendaten Lebender, keine kritische Infrastruktur, keine geschützten Werke)
- Kontextprüfung Namen und Orte (Test): Gemini prüft unsichere Orts- und Personennamen am Bild und mit der Google-Suche, Vorschläge als Notiz mit Quelle
- Notizen in der Prüfansicht anlegen, bearbeiten (✎, erste Fassung bleibt gespeichert) und löschen
- Erstlesung mit Gemini über Vertex AI oder die Gemini-API, optionale Nachkorrektur durch ein Modell einer anderen Familie
- Kostenvoranschlag vor dem Start, Kostenbremse während des Laufs
- Ergebnis als Word, Text oder JSON mit Herkunftsangaben; KI-Kennzeichnung nach EU-KI-Verordnung
- Prüfbericht mit Ampel je Seite und Stichprobenempfehlung, als CSV mit festen Spalten zum Sammeln
- Tabellen und Listen als Excel- oder CSV-Datei
- Verschlüsselte Schlüsseldatei (`.lmkey`, AES-256-GCM), damit man Zugangsdaten nicht jedes Mal eintippen muss

## Datenschutz und Kosten
Die Seite läuft vollständig im Browser. Scans und Schlüssel gehen nur an die gewählten Dienste.
Die Cloud-Modelle sind kostenpflichtig und werden über das Konto des eingetragenen Schlüssels abgerechnet.

## Fremdcode
pdf.js 6.5.438 (Mozilla, Apache-2.0, mit den Bilddekodern OpenJPEG und JBIG2), siehe `vendor/pdfjs-6.5.438/LICENSE*`.
