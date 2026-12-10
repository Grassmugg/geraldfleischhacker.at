# Gerald Fleischhacker – Website und Redaktionssystem

## Status
Die Website ist vollständig als **bereitstellbares Paket** enthalten. Ein **live nutzbares CMS** entsteht erst nach Verbindung eines GitHub-Repositories mit Pages CMS und einem Hostinganbieter. Es wurden keine Benutzerkonten angelegt, keine Domain umgestellt und keine Termine automatisch recherchiert.

## Einrichtung (einmalig)
1. GitHub-Repository **im Eigentum der mediafly.gmbh** erstellen und den Inhalt dieses Ordners ins Repository hochladen (inkl. versteckter `.pages.yml` und `.github`).
2. Beide Personen als eigene GitHub-Benutzer einladen: Eigentümer mit Admin-Rechten, Christoph mit Write-Rechten. Keine Passwörter teilen.
3. Repository mit **https://pagescms.org** verbinden und Zugriffsrechte bestätigen. Die Redaktionsbereiche „Website-Texte“ und „Tourtermine“ stammen aus `.pages.yml`. Vor Produktivbetrieb die Eingabemaske für Termine mit einem Testeintrag prüfen.
4. Website bei Cloudflare Pages oder Netlify aus dem GitHub-Repository deployen (statische Website; Publish Directory `/`). Automatische Deployments nach CMS-Änderungen aktivieren.
5. Christoph soll die DNS-Einträge von `geraldfleischhacker.at` entsprechend den **konkreten** Anweisungen des Hostinganbieters setzen. Keine Zugangsdaten über Chat verschicken.
6. HTTPS, www-Weiterleitung, mobile Ansicht und Kauf-Links testen.

## Redaktion
- `inhalt.json`: Texte und Kontakte, via Pages CMS editierbar.
- `termine.json`: Tourtermine unter dem Feld `termine`, via Pages CMS editierbar.
- `assets/`: Originalbilder, über Pages CMS hochladbar. Bildaustausch auf der Website erfordert aktuell eine Änderung der Bildpfade im HTML; dafür müsste die CMS-Konfiguration erweitert werden.
- Die GitHub-Action `validate.yml` prüft täglich die **Datenstruktur**, nicht ob Karten buchbar sind. Sie aktualisiert keine Termine und überprüft keine externen Webseiten.

## Vor Veröffentlichung zwingend klären
- Impressum: Firmenbuchnummer, Firmenbuchgericht, E-Mail, gegebenenfalls UID/Kammerdaten.
- Datenschutzerklärung passend zum tatsächlich eingesetzten Hoster/CMS und gegebenenfalls weitere Dienste.
- Ticketlinks einzeln überprüfen: Anbieterübersichten sind nicht direkte Event-Ticketlinks; kein automatischer Live-Abgleich vorhanden.
- Ö1-Originalbeleg und allfällige Logo-Nutzungsrechte; Publikumsreaktionen sind nicht namentlich belegt.
- Verwendungsrechte für alle Bilder bestätigen.
- Rechtliche und redaktionelle Freigabe der Inhalte.

## Technischer Hinweis
Beim Öffnen per Doppelklick verwendet die Website eingebaute Vorschau-Termine. **Online** lädt sie `inhalt.json` und `termine.json` und übernimmt CMS-Änderungen. Für lokale Tests z.B. `python -m http.server 8000` starten.
