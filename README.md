# Transkriptionspipeline

**Fähigkeit 1: Transkription handschriftlicher und maschinenschriftlicher Texte des 16. bis 19. Jahrhunderts**

Browser-Prototyp für die KI-gestützte Transkription historischer Archivalien. Eine einzige HTML-Datei, keine Installation.

▶ **Projektseite mit Start-Knopf:** https://simonschmitz3-89.github.io/Transkriptionspipeline/
▶ **Programm direkt:** https://simonschmitz3-89.github.io/Transkriptionspipeline/programm.html
⬇ **Herunterladen:** [`programm.html`](https://github.com/simonschmitz3-89/Transkriptionspipeline/raw/main/programm.html) speichern und doppelklicken.

Beide Wege führen immer zur neuesten Fassung. Der Prototyp wird laufend weiterentwickelt.

## Was sie kann
- PDF, JPEG, PNG oder ganze Ordner per Drag & Drop laden, auf Wunsch nur bestimmte Seiten („1-10“, „1-5, 8“)
- Datenschutzabfrage vor jedem Auftrag mit Laufzeit als Jahr, Zeitraum, Jahrzehnt oder Jahrhundert („1950–1975“, „1950er“, „20. Jh.“): Vorlagen nach dem Grenzjahr (150 Jahre vor dem laufenden Jahr, 2027: 1877) oder mit Schutzgründen nur lokal (z. B. LM Studio); nach dem Grenzjahr Cloud nur mit dokumentierter Selbsterklärung (keine Personendaten Lebender, keine kritische Infrastruktur, keine geschützten Werke)
- Kontextprüfung Namen und Orte (Test): Gemini prüft unsichere Orts- und Personennamen am Bild und mit der Google-Suche, Vorschläge als Notiz mit Quelle
- Prüfansicht mit Zeilennummern, markierter Zeile im Scan, Sprung zu Seite und Zeile (Strg+G), Volltextsuche über alle Seiten (auch ähnliche Schreibungen) und Arbeitsübersetzung zum Verstehen (der Text bleibt unverändert)
- Notizen in der Prüfansicht anlegen, bearbeiten (✎, erste Fassung bleibt gespeichert) und löschen
- Lernkartei: Korrekturen aus der Prüfansicht gehen beim nächsten Auftrag als Lesehilfe mit
- Automatische Sicherung des Arbeitsstands alle 30 Minuten mit Sicherungsverlauf
- Erstlesung mit Gemini über Vertex AI oder die Gemini-API, mit Transkribus (z. B. Text Titan II, über einen Vermittler) oder mit einem lokalen Modell (LM Studio, Ollama); optionale Nachkorrektur durch ein zweites Modell, hinter Transkribus zeilentreu durch Gemini 4 Carbon
- Batch-Modus der Gemini-API zum halben Preis (Auftrag jetzt erteilen, später abholen)
- Kostenvoranschlag vor dem Start, Kostenbremse während des Laufs
- Ergebnis als Word, Text oder JSON mit Herkunftsangaben; KI-Kennzeichnung nach EU-KI-Verordnung
- Prüfbericht mit Ampel je Seite und Stichprobenempfehlung, als CSV mit festen Spalten zum Sammeln
- Tabellen und Listen als Excel- oder CSV-Datei
- Verschlüsselte Schlüsseldatei (`.lmkey`, AES-256-GCM), damit man Zugangsdaten nicht jedes Mal eintippen muss
- Versionshinweis beim Start; eine Version mit bekannter Sicherheitslücke lässt sich sperren (`status.json`)

## Datenschutz und Kosten
Die Seite läuft vollständig im Browser. Scans und Schlüssel gehen nur an die gewählten Dienste; Transkribus wird über einen Vermittler bei Google Cloud in Frankfurt erreicht. Keine Cookies, kein Tracking, keine fremden Schriften. Einzelheiten: [Datenschutzerklärung](https://simonschmitz3-89.github.io/Transkriptionspipeline/datenschutz.html).

Die Cloud-Modelle sind kostenpflichtig und werden über das Konto des eingetragenen Schlüssels abgerechnet. Richtwerte je Seite: Gemini 4 Carbon ≈ 0,026 $ (seit 1.12.2026), Transkribus Titan II mit Carbon-Korrektur ≈ 0,08 $ (0,5 Transkribus-Credits je Bild plus Carbon).

## Sicherheit
Sicherheitslücken bitte vertraulich melden, siehe [`SECURITY.md`](SECURITY.md). Zu jeder Version gibt es eine SHA-256-Prüfsumme (`pruefsummen.txt`) und einen signierten Herkunftsnachweis.

## Fremdcode
pdf.js 6.5.438 (Mozilla, Apache-2.0, mit den Bilddekodern OpenJPEG und JBIG2), siehe `vendor/pdfjs-6.5.438/LICENSE*`.

## Eigene Instanz

Dienststellen und Privatpersonen können die Programmdatei selbst betreiben. Die Schritte (Prüfsumme, Google-Cloud-Projekt mit Ausgabenobergrenze als Not-Aus, Region EU, optional Batch über Vertex AI) stehen in [`anleitung-eigene-instanz.md`](anleitung-eigene-instanz.md).
