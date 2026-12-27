# Sicherheitsrichtlinie

Die Transkriptionspipeline ist ein privates Open-Source-Projekt (Betreuer: Simon Schmitz). Wir nehmen Sicherheitsmeldungen ernst.

## Unterstützte Version

Sicherheitskorrekturen gibt es nur für die jeweils aktuelle Version auf `main` (angezeigt im Programmkopf, z. B. „Version 1.3.9“). Ist eine Version wegen einer ungelösten Lücke gesperrt, zeigt das Programm das beim Start an und lässt keine neuen Aufträge zu.

## Sicherheitslücke melden

Bitte **nicht** als öffentliches Issue. Nutzen Sie stattdessen die vertrauliche Meldung über GitHub:
Reiter **Security** → **Report a vulnerability**. Ohne GitHub-Konto per E-Mail an simon.schmitz.such085@aleeas.com (Betreff „Sicherheit Transkriptionspipeline“).

Hilfreich sind: betroffene Version, Schritte zum Nachvollziehen, mögliche Auswirkung. Wir bestätigen den Eingang in der Regel innerhalb von sieben Tagen und melden uns, sobald eine Korrektur bereitsteht.

## Was die Anwendung schützt

- Scans, Texte und Zugangsschlüssel bleiben im Browser der Nutzenden und gehen nur an die selbst gewählten KI-Dienste.
- Eine Content Security Policy erlaubt Verbindungen nur zu diesen Diensten und lässt nur die eigenen, per Prüfsumme festgelegten Skripte zu.
- Die Schlüsseldatei ist mit AES-256-GCM verschlüsselt; der Schlüssel wird mit PBKDF2-SHA256 und 600.000 Durchläufen aus dem Passwort abgeleitet.
- Jede Änderung im Repository wird automatisch auf eingecheckte Geheimnisse geprüft.
- Zu jeder Version gibt es eine SHA-256-Prüfsumme (`pruefsummen.txt`) und einen signierten Herkunftsnachweis, dass `programm.html` unverändert aus dem Quellcode gebaut wurde:
  `gh attestation verify programm.html --repo simonschmitz3-89/Transkriptionspipeline`

## Was nicht dazugehört

Angriffe auf Dienste Dritter (Google, Anthropic, READ-COOP/Transkribus, GitHub) sind nicht Gegenstand dieser Richtlinie. Bitte testen Sie nur gegen eine eigene Kopie der Anwendung.
