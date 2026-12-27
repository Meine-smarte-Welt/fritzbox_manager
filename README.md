| 🇩🇪<br>**Deutsch** | [🇬🇧<br>**English**](README.en.md) | [🇳🇱<br>**Nederlands**](README.nl.md) |
|:-:|:-:|:-:|

[![YouTube abonnieren](https://img.shields.io/badge/YouTube-Abonnieren-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@meinesmartewelt?sub_confirmation=1)
[![Facebook](https://img.shields.io/badge/Facebook-Folgen-1877F2?logo=facebook&logoColor=white)](https://www.facebook.com/meinesmartewelt)
[![Instagram](https://img.shields.io/badge/Instagram-Folgen-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/meinesmartewelt)
[![TikTok](https://img.shields.io/badge/TikTok-Folgen-000000?logo=tiktok&logoColor=white)](https://www.tiktok.com/@meinesmartewelt)
[![Blog](https://img.shields.io/badge/Blog-Lesen-3b6642)](https://meinesmartewelt.de)
[![Unterstützen](https://img.shields.io/badge/Unterst%C3%BCtzen-Linktree-ed8c2a)](https://meinesmartewelt.de/linktree)

![FRITZ!Box Manager](docs/images/fritzbox_manager.webp)

# FRITZ!Box Manager

📖 Blogbeitrag: [https://meinesmartewelt.de](https://meinesmartewelt.de)

> **Teststand:** Geprüft gegen eine simulierte TR-064-Schnittstelle und mit Testdaten im Browser. Werte, Einheiten und Dienste anderer FRITZ!Box-Modelle und FRITZ!OS-Versionen können abweichen (siehe „Bekannte Einschränkungen“).

Home-Assistant-Integration mit Dashboard-Karte für die Systemdaten deiner FRITZ!Box – als Ersatz für die Karten rund um FRITZ!Box Tools. Die Karte zeigt Übersicht, Box, Internet und WLAN, öffnet deine Schwester-Integrationen **FRITZ!Box Anrufe**, **FRITZ!Box Netzwerk** und **FRITZ!Box Ereignisse** als Popup und hat einen Einstellungs-Tab mit Versionsanzeige.
<p>
  <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=Meine-smarte-Welt&amp;repository=fritzbox_manager&amp;category=integration"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Repository in Home Assistant öffnen" height="32"></a>
</p>
## Funktionsumfang

- **Übersicht:** Karteikarten für Internet-Status, Download, Upload, WLAN, Box, Datenmenge, DSL-Werte und Schnellzugriff auf die Module – **jede Karteikarte lässt sich einzeln ein- und ausschalten** (z. B. DSL bei Glasfaser).
- **Box:** Modell, Firmware (inkl. Hinweis auf verfügbares Update), Hardware, Laufzeit, bekannte Netzwerkgeräte, optional CPU-Temperatur (experimentell).
- **Internet:** Verbindungsstatus, Laufzeit, externe IPv4/IPv6, IPv6-Präfix, Leitungsraten, Datenmenge, letzter Fehler, DSL-Werte.
- **WLAN:** alle Funknetze mit Kanal, Standard, Geräten; Popup mit Details; Netze ein-/ausschalten (nur Administratoren, Ausschalten mit Zwei-Klick-Bestätigung).
- **Module:** Popups, die die Karten deiner Integrationen *FRITZ!Box Anrufe*, *Netzwerk* und *Ereignisse* einbetten. Entitäten werden automatisch erkannt; von Hand festlegbar.
- **Einstellungen:** App-Version mit Update-Hinweis, Verbindung, Optionen (Intervall, Ereignisse; optionale Einstellungen wie die CPU-Temperatur in einem einklappbaren Unterabschnitt), Wartung (Neu verbinden, Neustart – Zwei-Klick), Ereignisprotokoll.
- **Backup (experimentell, aber aktiv):** Sicherung der FRITZ!Box-Einstellungen anstoßen und im Home-Assistant-Konfigurationsordner speichern – siehe [EXPERIMENTELL.md](EXPERIMENTELL.md).
- Entitäten: Sensoren, Binärsensoren, WLAN-Schalter, Schaltflächen (Neustart, Neu verbinden).
- Sprachen: Deutsch, Englisch, Niederländisch.

## Neu in 0.5.0

Erste öffentliche Version.

- **Karteikarten einzeln ein-/ausschaltbar.** Jede Karteikarte der Übersicht hat einen eigenen Schalter (`show_tile_*`). Wer kein DSL hat (z. B. Glasfaser), schaltet *DSL-Leitung* aus; die DSL-Werte verschwinden dann auch in der Kategorie *Internet*.
- **Karten-Editor als Akkordeon.** Die Kategorien stehen als einklappbare Abschnitte im Editor; Karteikarten und Module liegen jeweils in ihrer Kategorie.
- **Optionen gebündelt.** Optionale Einstellungen (CPU-Temperatur, Anzahl Backups) stehen im Optionen-Dialog und in der Karte (*Einstellungen → Optionen*) in einem einklappbaren Abschnitt.
- **WLAN im HTTP-Modus** toleranter: nur die Netz-Grundangaben sind Pflicht, bei verweigerter unverschlüsselter Abfrage wird einmal die verschlüsselte Schnittstelle (Port 49443) genutzt; das gilt auch fürs Schalten. **Ungeprüft an einer echten Box**, Ursache nicht bestätigt. Hilft das nicht, nenne bitte den Grund, den die Karte unter *Einstellungen → Verbindung* zeigt.
- **CPU-Temperatur** (experimentell, aus) wird wie bei *FRITZ!Box Netzwerk* über die Weboberfläche der Box gelesen. **Backup** der Box-Einstellungen (experimentell, aktiv): siehe [EXPERIMENTELL.md](EXPERIMENTELL.md).
- Glasfaser-Modelle ohne DSL zeigen „–“ statt Nullwerten, und bei leerer WLAN-Liste nennt die Karte den Grund.

## Bilder

Alle Bilder zeigen **Testdaten** (keine echte FRITZ!Box). Die Badges „Experimentell“ und der Karten-Editor sind darauf nicht zu sehen.

| Übersicht | WLAN | WLAN-Popup |
|:-:|:-:|:-:|
| ![Übersicht (Testdaten)](docs/images/uebersicht.webp) | ![WLAN-Liste (Testdaten)](docs/images/wlan.webp) | ![WLAN-Popup (Testdaten)](docs/images/wlan-popup.webp) |

| Modul-Popup | Einstellungen |
|:-:|:-:|
| ![Modul-Popup mit Platzhalterkarte (Testdaten)](docs/images/modul-popup.webp) | ![Einstellungen (Testdaten)](docs/images/einstellungen.webp) |

Im Modul-Popup siehst du hier eine Platzhalterkarte; im Betrieb erscheint dort die Karte deiner Schwester-Integration.

## Voraussetzungen

- Home Assistant 2025.6 oder neuer.
- FRITZ!Box mit aktivierter TR-064-Schnittstelle („Zugriff für Anwendungen zulassen“ unter Heimnetz → Netzwerk → Netzwerkeinstellungen) und einem Benutzer mit den Rechten **FRITZ!Box Einstellungen** (und für Neustart/WLAN-Schalten entsprechende Rechte).
- Für die Popups: die Integrationen [FRITZ!Box Anrufe](https://github.com/Meine-smarte-Welt/fritzbox_anrufe), [FRITZ!Box Netzwerk](https://github.com/Meine-smarte-Welt/fritzbox_netzwerk) und [FRITZ!Box Ereignisse](https://github.com/Meine-smarte-Welt/fritzbox_ereignisse) (jeweils optional).

## Installation

**HACS:** Benutzerdefiniertes Repository `https://github.com/Meine-smarte-Welt/fritzbox_manager` (Kategorie *Integration*) hinzufügen. Herunterladen, Home Assistant neu starten.

**Manuell:** Ordner `custom_components/fritzbox_manager` nach `config/custom_components/` kopieren, neu starten.

Die Karte wird automatisch als Lovelace-Ressource (`/fritzbox_manager_files/fritzbox-manager-card.js`) eingetragen. Im YAML-Modus trägst du sie selbst ein (Typ *module*). Danach Browser neu laden (Strg+F5).

## Einrichtung

*Einstellungen → Geräte & Dienste → Integration hinzufügen → FRITZ!Box Manager.* Host (meist `fritz.box`), Benutzername, Passwort, optional HTTPS. Über „Neu konfigurieren“ änderst du die Zugangsdaten, über „Konfigurieren“ die Optionen.

## Die Karte

```yaml
type: custom:fritzbox-manager-card
```

Wichtige Schlüssel: `title`, `show_title`, `show_overview|system|internet|wifi|modules|settings`, `show_tile_internet|download|upload|wifi|box|traffic|dsl|quick`, `default_tab`, `zoom`, `read_only`, `entry_id` (nur bei mehreren Boxen), `module_calls_config`, `module_network_config`, `module_events_config`, `color_*`. Alles ist auch im grafischen Editor einstellbar. Beispiele: [`examples/`](examples/).

### Karteikarten ein- und ausschalten

Die Übersicht besteht aus Karteikarten. Jede lässt sich einzeln ausschalten, im grafischen Editor unter **Übersicht** oder per YAML:

```yaml
type: custom:fritzbox-manager-card
show_tile_dsl: false      # keine DSL-Werte (Übersicht und Kategorie „Internet“), z. B. bei Glasfaser
show_tile_quick: false    # kein Schnellzugriff
```

Schlüssel: `show_tile_internet`, `show_tile_download`, `show_tile_upload`, `show_tile_wifi`, `show_tile_box`, `show_tile_traffic`, `show_tile_dsl`, `show_tile_quick` (Standard jeweils `true`). `show_tile_dsl` blendet die DSL-Werte auch in der Kategorie *Internet* aus. Sind alle Karteikarten aus, zeigt die Übersicht einen Hinweis.

### Karten-Editor

Im grafischen Editor sind die Kategorien als **einklappbare Abschnitte (Akkordeon)** zusammengefasst: *Übersicht* (mit den Karteikarten), *Box*, *Internet*, *WLAN*, *Module* (mit den Modulen) und *Einstellungen*, danach *Darstellung*, *Bearbeiten* und *Farben*.

> Abweichung von den anderen Managern: Diese Karte hat keine Spaltenlisten und deshalb **keine** Suche, Filter, Sortierung oder Spaltenschalter.

## Farben

Leer = Theme-Standard. Erlaubt sind Hex, `rgb()`, `hsl()`, `var(--…)`; Ungültiges wird verworfen.

| Schlüssel | Bedeutung |
|---|---|
| `color_tab_active` | aktiver Tab |
| `color_success` / `color_warning` / `color_error` / `color_info` | Statusfarben |
| `color_row_icon` | Zeilensymbole |
| `color_live_banner` | Banner |
| `color_icon_<tab>` | Symbolfarbe je Kategorie |

## Services

| Service | Wirkung |
|---|---|
| `fritzbox_manager.set_wlan` | WLAN-Netz (`wlan1`…`wlan9`) ein-/ausschalten |
| `fritzbox_manager.reconnect` | Internetverbindung neu aufbauen |
| `fritzbox_manager.reboot` | Box neu starten |
| `fritzbox_manager.check_for_update` | App-Version bei GitHub prüfen |
| `fritzbox_manager.create_backup` | *Experimentell:* Backup der Box-Einstellungen erstellen (`password` erforderlich; nur Administratoren) |

Alle Services sind Administratoren vorbehalten; `entry_id` ist optional.

## Ereignisse

`fritzbox_manager_internet_offline`, `fritzbox_manager_internet_online`, `fritzbox_manager_ip_changed` (mit `ip`, `previous_ip`), `fritzbox_manager_update_available` (mit `version`), `fritzbox_manager_backup_created` (mit `filename`, `size`). Alle tragen `entry_id`. Abschaltbar; beim Start wird nur der Ausgangszustand gemerkt (keine Ereignisflut). Beispiele: [`examples/`](examples/).

## Sensoren

Firmware, Laufzeit der Box und der Verbindung, externe IPv4/IPv6, IPv6-Präfix, Download-/Upload-Rate, maximale Leitungsraten, empfangene/gesendete Daten, letzter Verbindungsfehler, WLAN-Geräte, bekannte Netzwerkgeräte, DSL-Störabstand und -Dämpfung (nur wenn die Box Werte liefert), CPU-Temperatur (nur mit aktivierter Option). Binärsensoren: Internet, Leitung, Firmware-Update. Schalter: je WLAN-Netz. Schaltflächen: Neustart, Neu verbinden.

## Versionsanzeige und Update-Hinweis

Die Version steht an drei Stellen: Karte → Zahnrad → *App-Version*, oben im Karten-Editor und im Optionen-Dialog. Alle 12 Stunden wird GitHub nach einer neueren Version gefragt. Ist GitHub nicht erreichbar, läuft alles normal weiter.

## Einstellungen

Abfrageintervall (10–600 s, Standard 30 s) und Ereignisse senden. Alle weiteren Einstellungen stehen im Optionen-Dialog (*Konfigurieren*) in einem einklappbaren Abschnitt **Optionale Einstellungen**: CPU-Temperatur (experimentell, aus; sie fragt die Weboberfläche der Box ab), Anzahl aufbewahrter Backups (1–50, Standard 10). In der Karte stehen sie unter *Einstellungen → Optionen → Optionale Einstellungen*. Experimentelles ist seit 0.5.1 immer aktiv und trägt das Badge „Experimentell“ (grüner Haken: funktioniert, rotes Kreuz: Problem); es gibt keinen Hauptschalter und kein `show_experimental` mehr, gespeicherte Werte werden ignoriert. Unter *Einstellungen* der Karte stehen außerdem Rückmeldung, Wunsch, die Liste der experimentellen Funktionen und „Meine smarte Welt“.

## Sicherheit

- Schreibende Aktionen (WLAN schalten, Neustart, Neu verbinden, Backup, Optionen) nur für Administratoren, im Backend geprüft.
- Riskante Aktionen mit Zwei-Klick-Bestätigung.
- Alle Texte in der Karte werden maskiert, Farbwerte nur über eine Allowlist übernommen.
- Host und HTTPS-Angabe werden nur Administratoren übermittelt; die Diagnose anonymisiert Zugangsdaten und Adressen.
- `read_only` blendet alle Bedienelemente aus.

## Rückmeldung und Datenschutz

- Rückmeldungen gehen an `https://feedback.meinesmartewelt.de/`. Gesendet wird **nur nach Deinem Klick** auf „Senden“ bzw. „Absenden“.
- Der grüne Haken sendet Projekt, Version, Funktionsschlüssel und die Home-Assistant-Version. Das Fenster zeigt vorher genau diese Angaben.
- Rotes Kreuz, „Rückmeldung geben“ und „Wunsch vorschlagen“ öffnen die Seite in einem Fenster. **Das Popup lädt erst nach einem Klick die Seite auf feedback.meinesmartewelt.de.** Dort kannst Du Text und Bilder hinzufügen.
- Es werden keine Namen, Entitäts-IDs, Adressen oder Protokolle automatisch mitgeschickt.
- Ob Du zu einer Funktion schon eine Rückmeldung gegeben hast, merkt sich Home Assistant in Deinen Benutzerdaten (`frontend/user_data`, Schlüssel `fritzbox_manager_feedback`), nur für die aktuelle Version.
- Tickets und Hilfe: [meinesmartewelt.de/meine-tickets](https://meinesmartewelt.de/meine-tickets).

## Rückmeldung und Datenschutz

- Rückmeldungen gehen an `https://feedback.meinesmartewelt.de/`. Gesendet wird **nur nach Deinem Klick** auf „Senden“ bzw. „Absenden“.
- Der grüne Haken sendet Projekt, Version, Funktionsschlüssel und die Home-Assistant-Version. Das Fenster zeigt vorher genau diese Angaben.
- Rotes Kreuz, „Rückmeldung geben“ und „Wunsch vorschlagen“ öffnen die Seite in einem Fenster. **Das Popup lädt erst nach einem Klick die Seite auf feedback.meinesmartewelt.de.** Dort kannst Du Text und Bilder hinzufügen.
- Es werden keine Namen, Entitäts-IDs, Adressen oder Protokolle automatisch mitgeschickt.
- Ob Du zu einer Funktion schon eine Rückmeldung gegeben hast, merkt sich Home Assistant in Deinen Benutzerdaten (`frontend/user_data`, Schlüssel `fritzbox_manager_feedback`), nur für die aktuelle Version.
- Tickets und Hilfe: [meinesmartewelt.de/meine-tickets](https://meinesmartewelt.de/meine-tickets).

## Bekannte Einschränkungen

- **Begrenzter Praxistest.** Die automatischen Tests laufen gegen eine simulierte TR-064-Schnittstelle (Backend) und mit Testdaten im Browser (Karte). Dienste, Werte und Einheiten anderer FRITZ!Box-Modelle und FRITZ!OS-Versionen sind **ungeprüft**; je nach Modell können Werte fehlen. Abweichungen bitte als Issue melden.
- **Gast-WLAN und Frequenzband sind Heuristiken:** Nutzt die Box keine passenden Angaben, gilt bei mindestens drei Netzen das letzte als Gast-Netz, das Band wird aus dem Kanal abgeleitet (6 GHz wird nicht unterschieden).
- **Keine CPU-/RAM-Auslastung.** Nur die CPU-Temperatur, experimentell, über die nicht öffentlich dokumentierte Weboberfläche der Box (standardmäßig aus). Der Benutzer braucht Zugriff auf die Weboberfläche; Fehlergründe stehen in der Karte unter *Einstellungen → Verbindung* (`cpu: web_login` = Anmeldung abgelehnt, `web_blocked` = Anmeldung gesperrt, `web_unreachable` = Weboberfläche nicht erreichbar, `web_http`/`web_no_data` = unerwartete Antwort).
- **Nur teilweise übersetzt geprüft:** Englisch und Niederländisch sind nicht von Muttersprachlern geprüft.
- Die Popups brauchen die jeweilige Schwester-Integration samt Karte; ohne sie zeigt die Karte eine Anleitung statt der Funktion.
- **Backup ist ungeprüft:** Ob die Box die Sicherung über TR-064 ausliefert, hängt von Modell, FRITZ!OS, Benutzerrechten und ggf. Zwei-Faktor-Bestätigung ab; es kann mit einem Fehlertext enden. Verlangt die Box eine Bestätigung, muss sie innerhalb von 2 Minuten per Taste an der Box per Telefoncode oder mit dem Code der Authenticator-App erfolgen. Für den App-Code läuft das Backup über die nicht von AVM dokumentierte Weboberfläche; der Schlüssel der App wird nicht gespeichert. Zeitgesteuerte Backups per Automation laufen dann nicht ohne dein Zutun. Das Kennwort wird nicht gespeichert – ohne es lässt sich die Datei nicht an der Box einspielen. Das Dateiformat wird nicht geprüft (nur Größe und Typ). Das Einspielen geschieht bewusst nur an der Box selbst (*System → Sicherung*).
- **Glasfaser-Modelle haben keine DSL-Werte** (z. B. FRITZ!Box 5690 Pro): Dort bleiben die DSL-Felder leer.
- Notification Center (`#nc`) ist nicht angebunden.

## Fehlerbehebung

- *Karte nicht gefunden:* Seite mit Strg+F5 neu laden; im YAML-Modus die Ressource von Hand eintragen.
- *Anmeldung schlägt fehl:* TR-064 und Benutzerrechte an der Box prüfen.
- *Popup zeigt „nicht gefunden“:* Schwester-Integration installieren oder Entitäten über `module_*_config` angeben.
- Fehler bitte mit Diagnose-Download unter [Issues](https://github.com/Meine-smarte-Welt/fritzbox_manager/issues) melden.

## Versionshistorie

| Version | Änderungen |
|---|---|
| **0.6.0** | Backup: verlangt die Box eine zusätzliche Bestätigung (Zwei-Faktor), zeigt die Karte, wie du bestätigst (Taste, Telefon oder Code aus der Authenticator-App), wartet bis zu 2 Minuten und lässt sich abbrechen. Behoben (#1): Das Modul „Anrufe“ zeigt Live-Anzeige, Anrufbeantworter, Statistik, Einstellungen, Filter und Suche. |
| **0.5.1** | Experimentelles ist immer aktiv und nur gekennzeichnet: Hauptschalter, Schalter für das Backup und `show_experimental` entfallen (gespeicherte Werte werden ignoriert). Neu: Badge „Experimentell“ mit grünem Haken und rotem Kreuz (Rückmeldung nur nach Klick), Rückmeldung, Wunsch, Liste der experimentellen Funktionen und „Meine smarte Welt“ in den Einstellungen, Abo- und Linktree-Hinweis in den Dialogen, Schaltflächen und Abschnitt „Rückmeldung und Datenschutz“ in der README, Release-Workflow. |
| **0.5.0** | Erste öffentliche Version: Integration, Karte mit 6 Kategorien, Karteikarten der Übersicht einzeln ein-/ausschaltbar, Karten-Editor mit Akkordeon, Module-Popups, WLAN-Schalten, Versionsanzeige, Optionen in einklappbarem Abschnitt. Experimentell: Backup (aktiv), CPU-Temperatur (Option, aus). |

## Datei-Integrität

Die `.py`-, `.js`- und `.yaml`-Dateien tragen den SHA256-Hash ab Zeile 2 in der ersten Zeile (`tail -n +2 datei | sha256sum`). Für JSON-Dateien:

| Datei | SHA256 |
|---|---|
| `custom_components/fritzbox_manager/manifest.json` | `2d4e019cc097d2478f07f7d428232374f8e08fb9c8399dae15dec6c7b31c51a1` |
| `custom_components/fritzbox_manager/strings.json` | `cb96cddf601fa087793fce392240f9f75e7e2fc0b8dd30eacc886f1bcd673c7c` |
| `custom_components/fritzbox_manager/icons.json` | `b8b33129c6a6251f46d807f220e325b85d5923ec945e91a33b77a1f2f529ce0e` |
| `custom_components/fritzbox_manager/translations/de.json` | `cb96cddf601fa087793fce392240f9f75e7e2fc0b8dd30eacc886f1bcd673c7c` |
| `custom_components/fritzbox_manager/translations/en.json` | `cb4d3dfdcab09a8fc7d312f9d84abc67420c8bf6c59dabf923901a9357783cc5` |
| `custom_components/fritzbox_manager/translations/nl.json` | `9560c2d06b71b6cc7b2b1297456def594c8ae397586e3f87fc9a6203804daea6` |
| `hacs.json` | `360a813ce8c9ed6a42abd57d21c4b416646ffe3fe6777d8fd89145e9ef989a71` |

## Lizenz

MIT, siehe [LICENSE](LICENSE).
