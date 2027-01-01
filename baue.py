"""Baut lesemaschine/index.html aus vorlage.html und regeln/transkription.md.

Aufruf (aus dem Repo-Ordner):  python lesemaschine/baue.py

Setzt den freigegebenen Systemprompt, die beiden Abkürzungsmodi und den Nachkorrektur-Prompt
(regeln/nachkorrektur.md) wörtlich ein, damit die
Lesemaschine dieselben Regeln nutzt wie die Pipeline. Nach jeder neuen Regelversion erneut
ausführen und index.html mit committen.
"""
import base64
import json
import os
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
# Im Projekt-Repo liegt regeln/ eine Ebene höher, im öffentlichen Repo „lesemaschine“ daneben.
REGELORDNER = HIER / "regeln" if (HIER / "regeln").is_dir() else HIER.parent / "regeln"
REGELN = REGELORDNER / "transkription.md"
REGELN_K = REGELORDNER / "nachkorrektur.md"   # Stufe 4, wie pipeline/nachkorrektur.py
REGELN_L = REGELORDNER / "lernkartei.md"      # Lernkartei-Zusatz (freigegeben 6.12.2026)
REGELN_KH = REGELORDNER / "nachkorrektur_htr.md"   # Stufe 4 hinter einer HTR-Erstlesung (Transkribus), HTR-Regel 2.0


def codeblock_nach(text: str, ueberschrift: str) -> str:
    """Erster ```-Block nach der Zeile, die `ueberschrift` enthält."""
    pos = text.find(ueberschrift)
    if pos < 0:
        sys.exit(f"Abschnitt nicht gefunden: {ueberschrift}")
    m = re.search(r"```\n(.*?)\n```", text[pos:], re.S)
    if not m:
        sys.exit(f"Kein Codeblock nach: {ueberschrift}")
    return m.group(1)


VERBINDUNGEN = [
    # Gemini: nur die tatsächlich genutzten Rechner (Befund G-04; vorher *.googleapis.com, das auch fremde
    # Speicher-Buckets zuließ). Neue Vertex-Region? Hier ergänzen.
    "https://generativelanguage.googleapis.com",           # Google AI Studio inkl. Datei- und Batch-Schnittstelle
    "https://aiplatform.googleapis.com", "https://aiplatform.eu.rep.googleapis.com",
    "https://europe-west3-aiplatform.googleapis.com", "https://europe-west4-aiplatform.googleapis.com",
    "https://api.anthropic.com",         # Claude
    # 1.3.17 (01.01.2027, Entscheidung Simon S.): Batch über Vertex AI auch auf der öffentlichen Seite wählbar;
    # Projekt und Bucket verantworten die Nutzenden. Eigene Instanzen engen das über TP_ZUSATZ_VERBINDUNGEN auf ihren Bucket ein.
    "https://storage.googleapis.com",
    # eigener Transkribus-Vermittler (Cloud Function). Noch breit, weil jede Umgebung ihren eigenen hat; ab Phase 3
    # wird die konkrete Adresse beim Bauen über TP_ZUSATZ_VERBINDUNGEN gesetzt und die Platzhalter entfallen (G-04).
    "https://*.run.app", "https://*.cloudfunctions.net",
    # lokaler Modellserver auf demselben Rechner, nur die üblichen Ports von LM Studio (1234) und Ollama (11434);
    # alle anderen Dienste des eigenen Rechners bleiben für die Seite unerreichbar (Befund S-022, 27.12.2026)
    "http://127.0.0.1:1234", "http://localhost:1234", "http://127.0.0.1:11434", "http://localhost:11434",
    "'self'", "https://simonschmitz3-89.github.io",          # status.json: Versionshinweis und Sperrstatus (T4/G6)
]


def pruefsumme_und_status(version: str, baustand: str) -> None:
    """P9/T4/G6 (Sicherheits- und Rechtsmodul, 26.12.2026): Prüfsumme der Programmdatei und status.json schreiben.
    status.json fragt jedes Programm beim Start ab (Versionshinweis, Sperre). Die Sperre selbst steht in
    sperre.json und wird nur nach Regel G6 geändert (sicherheitsmodul/richtlinien/sperre.md)."""
    import hashlib
    summe = hashlib.sha256((HIER / "programm.html").read_bytes()).hexdigest()
    (HIER / "pruefsummen.txt").write_text(
        f"# SHA-256-Prüfsummen, Transkriptionspipeline {version}, gebaut {baustand}\n"
        f"# Prüfen unter Windows:  certutil -hashfile programm.html SHA256\n"
        f"# Prüfen unter Linux/macOS:  sha256sum programm.html   bzw.   shasum -a 256 programm.html\n"
        f"{summe}  programm.html\n", encoding="utf-8")
    sperre_datei = HIER / "sperre.json"
    sperre = json.loads(sperre_datei.read_text(encoding="utf-8")) if sperre_datei.exists() else {"aktiv": False}
    status = {"anwendung": "Transkriptionspipeline", "version": version, "gebaut": baustand,
              "programm_sha256": summe, "sperre": sperre}
    # Stand der Datenschutzerklärung (31.12.2026): steht in datenschutz.html als <meta name="datenschutz-stand" content="JJJJ-MM-TT">;
    # das Programm zeigt bei einer Änderung einmal je Browser einen Hinweis.
    import re
    ds = HIER / "datenschutz.html"
    m = re.search(r'<meta name="datenschutz-stand" content="(\d{4}-\d{2}-\d{2})">', ds.read_text(encoding="utf-8")) if ds.exists() else None
    if m:
        status["datenschutz_stand"] = m.group(1)
    (HIER / "status.json").write_text(json.dumps(status, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def verbindungen(zusatz):
    """Gibt eine eigene Instanz einen Bucket frei, gilt nur dieser statt ganz Cloud Storage (1.3.17)."""
    eng = any(z.startswith("https://storage.googleapis.com/") for z in zusatz)
    return [v for v in VERBINDUNGEN if not (eng and v == "https://storage.googleapis.com")] + zusatz


def csp_einsetzen(html: str, startseite: bool = False) -> str:
    import base64
    import hashlib
    import os
    marke = "<!--__CSP__-->"
    # Beim erneuten Bauen der Startseite steht dort schon eine Richtlinie: durch die Marke ersetzen und neu berechnen
    html = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>', marke, html, count=1)
    if marke not in html:
        sys.exit("Marke <!--__CSP__--> fehlt")
    hashes = []
    # Endmarke tolerant erkennen (Groß-/Kleinschreibung, Leerzeichen) wie der Browser; Befund CodeQL #8, 27.12.2026.
    # Ein nicht erkannter Block bliebe ohne Hash und würde von der CSP blockiert (sicherer Fehlerfall).
    for m in re.finditer(r"<script(\s[^>]*)?>(.*?)</script[^>]*>", html, re.S | re.I):
        attr = m.group(1) or ""
        typ = re.search(r'type\s*=\s*["\']?([^"\'\s>]+)', attr, re.I)
        if typ and typ.group(1).lower() not in ("text/javascript", "module"):
            continue   # z. B. text/plain (eingebettetes pdf.js) wird nicht ausgeführt
        if re.search(r"\bsrc\s*=", attr, re.I):
            sys.exit("Externes Skript gefunden – nicht erlaubt (alles einbetten)")
        h = base64.b64encode(hashlib.sha256(m.group(2).encode("utf-8")).digest()).decode()
        hashes.append(f"'sha256-{h}'")
    zusatz = os.environ.get("TP_ZUSATZ_VERBINDUNGEN", "").split()
    if startseite:   # Startseite: keine Verbindungen, nur eigene Schriften
        regeln = ["default-src 'none'", "script-src " + " ".join(hashes), "style-src 'unsafe-inline'",
                  "font-src 'self'", "img-src 'self' data:", "base-uri 'none'", "form-action 'none'", "object-src 'none'"]
        return html.replace(marke, f'<meta http-equiv="Content-Security-Policy" content="{"; ".join(regeln)}">', 1)
    regeln = [
        "default-src 'none'",
        "script-src " + " ".join(hashes) + " blob: 'wasm-unsafe-eval'",   # 1.3.14: WebAssembly für pdf.js-Dekoder; erlaubt kein eval von JavaScript
        "worker-src blob:",
        "style-src 'unsafe-inline'",
        "img-src data: blob:",
        "connect-src " + " ".join(verbindungen(zusatz)),
        "base-uri 'none'",
        "form-action 'none'",
        "object-src 'none'",
    ]
    return html.replace(marke, f'<meta http-equiv="Content-Security-Policy" content="{"; ".join(regeln)}">', 1)


def main():
    md = REGELN.read_text(encoding="utf-8")
    md_k = REGELN_K.read_text(encoding="utf-8")
    md_l = REGELN_L.read_text(encoding="utf-8")
    version = re.search(r"\*\*Regelversion:\*\*\s*([\d.]+)", md).group(1)
    version_k = re.search(r"\*\*Regelversion:\*\*\s*([\d.]+)", md_k).group(1)
    regeln = {
        "version": version,
        "systemprompt": codeblock_nach(md, "## Systemprompt"),
        "modi": {
            "buchstabenbestand": codeblock_nach(md, "**Modus `buchstabenbestand`:**"),
            "aufloesen": codeblock_nach(md, "**Modus `aufloesen`:**"),
        },
        "version_nachkorrektur": version_k,
        "nachkorrektur": codeblock_nach(md_k, "## Systemprompt"),
        "version_lernkartei": re.search(r"\*\*Regelversion:\*\*\s*([\d.]+)", md_l).group(1),
        "lernkartei": codeblock_nach(md_l, "## Systemprompt"),
    }
    if REGELN_KH.exists():
        md_kh = REGELN_KH.read_text(encoding="utf-8")
        regeln["version_nachkorrektur_htr"] = re.search(r"\*\*Regelversion:\*\*\s*([\d.]+)", md_kh).group(1)
        regeln["nachkorrektur_htr"] = codeblock_nach(md_kh, "## Systemprompt")
    if "{LISTE}" not in regeln["lernkartei"]:
        sys.exit("Platzhalter {LISTE} fehlt in regeln/lernkartei.md")
    for platzhalter in ("{PDF_SEITE}", "{JAHRHUNDERT}", "{ABKUERZUNGSMODUS}"):
        if platzhalter not in regeln["systemprompt"]:
            sys.exit(f"Platzhalter fehlt im Systemprompt: {platzhalter}")
    vorlage = (HIER / "vorlage.html").read_text(encoding="utf-8")
    marke = "/*__REGELN__*/null"
    if marke not in vorlage:
        sys.exit("Marke /*__REGELN__*/null fehlt in vorlage.html")
    # </script> im Text würde den Skriptblock beenden — vorsorglich maskieren
    daten = json.dumps(regeln, ensure_ascii=False, indent=1).replace("</", "<\\/")
    # pdf.js (Apache-2.0) einbetten, damit PDFs ohne Zugriff auf ein CDN verarbeitet werden können
    pdfjs = HIER / "vendor" / "pdfjs-6.5.438"
    eingebettet = ""
    pdfjs_hash = {}
    # Erwartete Prüfsummen der mitgelieferten pdf.js-Dateien (Befund G-10): Änderung in vendor/ fällt beim Bauen auf.
    # 1.3.14 (Befund S-026): pdf.js 6.5.438, legacy-Build für ältere Browser; geprüft am 01.01.2027 gegen das npm-Paket
    # pdfjs-dist@6.5.438 (Integrität sha512-vg8Pw1x+AFKy4AMDvhuWl5cOYV8d698UoEANoFFhc79hqXDnZQqnOXoxw3HG907WHOg1JYOvLhP756boddFxpA==).
    # Die WebAssembly-Dekoder (JPEG 2000, JBIG2, Farbprofile) werden mit eingebettet, damit gescannte Archiv-PDFs lesbar bleiben.
    ERWARTET = {"pdf.min.mjs": "522ad2c83bc8a0010e7f0cc60d0892b77c8d2bf2c9702dc12288311d94270f42",
                "pdf.worker.min.mjs": "b4c8353ded0d88d2e2009574a29eb4e0c3ff7e942ecdf51ef5f71566a9667f31",
                "openjpeg.wasm": "7ea4b2b04613370ad4e9c1162da750cc88b4b176eac0d0c164b3caff23fc0a46",
                "jbig2.wasm": "466f45c2a61a698152fb5400c27e56ff2ceb73dcb71fde3fc366a502308eaab0",
                "qcms_bg.wasm": "663d86126d5f5fcb1c61490f94353e2a8375660b8c5498ab3ebab5a34b08800e"}
    for el_id, datei in (("pdfjsHaupt", "pdf.min.mjs"), ("pdfjsWorker", "pdf.worker.min.mjs"),
                         ("pdfjsOpenjpeg", "openjpeg.wasm"), ("pdfjsJbig2", "jbig2.wasm"), ("pdfjsQcms", "qcms_bg.wasm")):
        roh = (pdfjs / datei).read_bytes()
        if __import__("hashlib").sha256(roh).hexdigest() != ERWARTET[datei]:
            sys.exit(f"{datei}: Prüfsumme weicht vom offiziellen pdfjs-dist ab – Datei verändert?")
        code = base64.b64encode(roh).decode("ascii") if datei.endswith(".wasm") else roh.decode("utf-8")
        if "</script" in code.lower():
            sys.exit(f"{datei} enthält </script — kann nicht eingebettet werden")
        eingebettet += f'<script type="text/plain" id="{el_id}">{code}</script>\n'
        pdfjs_hash[el_id] = __import__("hashlib").sha256(code.encode("utf-8")).hexdigest()
    if "/*__PDFJS_HASH__*/null" not in vorlage:
        sys.exit("Marke /*__PDFJS_HASH__*/null fehlt in vorlage.html")
    html = vorlage.replace(marke, daten).replace("<!--__PDFJS__-->", eingebettet).replace("/*__PDFJS_HASH__*/null", json.dumps(pdfjs_hash))
    # Baustand sichtbar im Kopf, damit man erkennt, ob die neueste Version geladen ist
    from datetime import datetime
    from zoneinfo import ZoneInfo
    # TP_BAUSTAND erlaubt, einen Bau exakt nachzuvollziehen (Herkunftsprüfung P9 im Workflow)
    baustand = os.environ.get("TP_BAUSTAND") or datetime.now(ZoneInfo("Europe/Berlin")).strftime("%d.%m.%Y, %H:%M Uhr")
    html = html.replace("__BAUSTAND__", baustand)
    # Versionsnummer (aus WERKZEUG in vorlage.html) sichtbar im Kopf und auf der Startseite (Simon, 25.12.2026)
    import re as _rv
    mv = _rv.search(r'const WERKZEUG = "Transkriptionspipeline (\d+(?:\.\d+)+)"', vorlage)
    programmversion = mv.group(1) if mv else "?"
    html = html.replace("__VERSION__", programmversion)
    # Content Security Policy (Sicherheitskonzept 26.12.2026): GitHub Pages setzt keine Kopfzeilen, deshalb als
    # <meta>-Tag. Ausführbare Inline-Skripte werden über ihren SHA-256-Hash zugelassen, nichts sonst; Verbindungen
    # nur zu den Diensten, die die Anwendung kennt. Weitere Ziele (z. B. ein lokaler Server im Netz eines Archivs)
    # über die Umgebungsvariable TP_ZUSATZ_VERBINDUNGEN beim Bauen ergänzen.
    html = csp_einsetzen(html)
    ziel = sys.argv[1] if len(sys.argv) > 1 else "index.html"   # öffentliches Repo: programm.html
    (HIER / ziel).write_text(html, encoding="utf-8")
    # Startseite (index.html) zieht Stand und Dateigröße automatisch nach, damit sie zum Programm passt
    import re as _re
    idx = HIER / "index.html"
    if idx.exists() and ziel == "programm.html":
        groesse = f"{(HIER / ziel).stat().st_size / 1e6:.1f}".replace(".", ",")
        jetzt = baustand
        t = idx.read_text(encoding="utf-8")
        t = _re.sub(r"(?:Prototyp|Version) [\d.]+ vom [^·<]+", f"Version {programmversion} vom {jetzt} ", t, count=1)
        t = _re.sub(r"eine Datei, [\d,]+ MB", f"eine Datei, {groesse} MB", t, count=1)
        idx.write_text(csp_einsetzen(t, startseite=True), encoding="utf-8")
    if ziel == "programm.html":
        pruefsumme_und_status(programmversion, baustand)
    print(f"{ziel} gebaut — Version {programmversion}, Regelversion {version}, "
          f"Nachkorrektur {version_k}, Lernkartei {regeln['version_lernkartei']}, Systemprompt {len(regeln['systemprompt'])} Zeichen")


if __name__ == "__main__":
    main()
