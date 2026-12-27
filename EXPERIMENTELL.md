# Experimentelle Funktionen – FRITZ!Box Manager

Stand: Version 0.6.0. Experimentelle Funktionen sind **nicht an einer echten FRITZ!Box geprüft**, aber seit 0.5.1 **immer aktiv und sichtbar** (nur Administratoren und nur per Klick). Es gibt keinen Hauptschalter, keinen Schalter für das Backup und keine Karten-Option `show_experimental` mehr; gespeicherte Werte werden ignoriert. Jede Funktion trägt das Badge „Experimentell“ (grüner Haken: funktioniert, rotes Kreuz: Problem); nach einer Rückmeldung verschwindet es für diese Version. Die Liste steht in der Karte unter *Einstellungen*.

## Übersicht

| Funktion | Seit | Schalter | Status |
|---|---|---|---|
| Backup der Box-Einstellungen (`backup`) | 0.5.0 | immer aktiv | experimentell, ungeprüft an echter Box |
| Backup: Bestätigung an der Box (`backup_confirm`) | 0.6.0 | immer aktiv, sobald die Box sie verlangt | experimentell, nur gegen eine nachgebaute Box geprüft |
| Backup mit Code der Authenticator-App (`backup_authenticator`) | 0.6.0 | immer aktiv, sobald die Box die App anbietet | experimentell, nur gegen eine nachgebaute Box geprüft |
| Modul „Anrufe“ vollständig (`calls_full`) | 0.6.0 | immer aktiv | experimentell, nur im Testbrowser mit Testdaten geprüft |
| CPU-Temperatur (`cpu_temperature`) | 0.5.0 | Option „CPU-Temperatur“ (Abschnitt *Optionale Einstellungen*, Standard aus, weil sie die Weboberfläche abfragt) | experimentell, liest über die Weboberfläche statt TR-064, ungeprüft in diesem Projekt |
| WLAN im HTTP-Modus (Änderung, kein Schalter) | 0.5.0 | – | ungeprüft: tolerantere Abfrage und Rückfall auf die verschlüsselte TR-064-Schnittstelle |

## Backup

**Was es tut:** Die Karte (Einstellungen → Experimentell → *Backup jetzt erstellen*) oder der Service `fritzbox_manager.create_backup` bittet die Box über TR-064 (`DeviceConfig1` / `X_AVM-DE_GetConfigFile`) um eine Sicherung der Einstellungen. Du vergibst dafür ein Kennwort; es wird nur für diesen Aufruf an die Box gesendet, **nicht gespeichert und nicht protokolliert**. Die Datei landet unter `config/fritzbox_manager_backups/` als `<Modell>_<Firmware>_<Datum>_<Zeit>.export` (Rechte 0600). Es werden höchstens so viele eigene Backups behalten, wie unter *Anzahl aufbewahrter Backups* (1–50, Standard 10) eingestellt ist; ältere eigene Dateien werden gelöscht.

**Was es nicht tut:** Es spielt nichts zurück. Das Einspielen geschieht an der Box unter *System → Sicherung*, mit dem vergebenen Kennwort. Das Dateiformat wird nicht geprüft (nur Größe und dass es keine HTML-Seite ist).

**Absicherung:** nur Administratoren; Download nur vom konfigurierten Host, ohne Weiterleitungen; Größenlimit 64 MiB; Dateiname bereinigt.

### Testschritte (bitte an deiner Box durchführen)

1. Version 0.5.1 installieren, Home Assistant neu starten, Browser mit Strg+F5.
2. Benutzer der Integration: Recht **FRITZ!Box Einstellungen** vorhanden? Ist eine Zwei-Faktor-Bestätigung für Einstellungsänderungen aktiv, halte das Bestätigungsgerät bereit.
3. Kennwort eintragen (die Box kann bestimmte Zeichen ablehnen; Fehlergründe siehe unten), *Backup jetzt erstellen*.
4. Erwartet: Banner „Backup läuft …“, danach Meldung und ein Eintrag in der Liste; Datei im Ordner `fritzbox_manager_backups`. Ereignis `fritzbox_manager_backup_created`.
5. Gegenprobe: Datei an der Box unter *System → Sicherung → Wiederherstellen* nur prüfen, wenn du das bewusst willst.
6. Bitte melden: Modell, FRITZ!OS, ob es klappte, sonst den angezeigten Fehlergrund und den Diagnose-Download.

### Mögliche Fehlergründe

Kennwort zu kurz/lang/ungültige Zeichen, fehlende Rechte, Dienst nicht unterstützt, Box lehnt ab („Internal Server Error“, z. B. wegen Zwei-Faktor oder Rechten), HTTP-Fehler, unerwarteter Inhalt, Datei zu groß oder leer.

## CPU-Temperatur

**Wie es funktioniert:** Der Wert kommt nicht aus TR-064 (`get_cpu_temperatures`), sondern wie bei *FRITZ!Box Netzwerk* aus der Weboberfläche der Box (`login_sid.lua`, `data.lua`, Seite `ecoStat`, Reihe `cputemp`). Die Sitzungs-ID wird bis zu 15 Minuten wiederverwendet, damit die Box nicht bei jeder Abfrage eine Anmeldung meldet. Es wird zuerst `http://<Adresse>` genutzt, bei eingeschalteter verschlüsselter Verbindung zuerst `https://<Adresse>`.

**Warum ungeprüft:** Anmeldung und Auswertung sind aus der Netzwerk-Integration übernommen, bei der der Wert an einer echten Box funktioniert. In diesem Projekt wurde er nur gegen eine simulierte Weboberfläche geprüft.

### Testschritte

1. *Konfigurieren → Optionale Einstellungen → CPU-Temperatur* einschalten (oder in der Karte unter *Einstellungen → Optionen → Optionale Einstellungen*).
2. Nach spätestens einem Abfrageintervall erscheint in der Karte (*Box → Informationen*) die CPU-Temperatur und der Sensor *CPU-Temperatur*.
3. Zeigt die Karte unter *Einstellungen → Verbindung* einen Eintrag `cpu: …`: `web_login` = Anmeldung abgelehnt (Benutzer braucht Zugriff auf die Weboberfläche), `web_blocked` = Anmeldung vorübergehend gesperrt, `web_unreachable` = Weboberfläche nicht erreichbar, `web_http` / `web_no_data` = unerwartete Antwort.
4. Bitte melden: Modell, FRITZ!OS, ob der Wert stimmt (Vergleich mit *FRITZ!Box Netzwerk*).

## WLAN im HTTP-Modus (Änderung)

**Beobachtung:** Mit „Verschlüsselte Verbindung (HTTPS)“ lädt die WLAN-Liste, ohne nicht. Die genaue Ursache ist **nicht bestätigt**.

**Änderung:** Pflicht ist nur noch die Grundabfrage je Netz (`GetInfo`); Zusatzangaben (Geräteanzahl, Band) dürfen fehlen, ohne dass die ganze Liste leer wird. Verweigert die Box die unverschlüsselte Abfrage, wird einmal über die verschlüsselte Schnittstelle (Port 49443, gleiche Adresse und Zugangsdaten) gelesen; dasselbe gilt für das Ein-/Ausschalten.

### Testschritte

1. Verbindung **ohne** HTTPS einrichten, Karte → *WLAN* öffnen.
2. Erwartet: alle Netze erscheinen. Sonst: Grund unter *Einstellungen → Verbindung* (`wlan: …`) und Diagnose-Download melden.
3. Ein Gastnetz aus- und wieder einschalten (HTTP-Modus).

## Backup: Bestätigung an der Box

Meldet die Box beim Backup den Fehler 866 („zusätzliche Bestätigung nötig“), fordert die Integration die Bestätigung über `X_AVM-DE_Auth` an. Die Karte zeigt oben, wie du bestätigst, und wartet bis zu 2 Minuten. *Abbrechen* beendet den Vorgang. Die Abfrage der Box läuft währenddessen weiter. 

### Code der Authenticator-App

Bietet die Box die Bestätigung per App an, erscheint ein Feld für den 6-stelligen Code. TR-064 kann den Code nicht entgegennehmen: Die Integration meldet sich dann an der Weboberfläche an (`twofactor.lua`, danach `firmwarecfg`). Das ist von AVM nicht dokumentiert und kann sich mit jeder FRITZ!OS-Version ändern. Nach 3 abgelehnten Codes bricht das Backup ab. Code und App-Schlüssel werden nicht gespeichert, automatische Backups ohne Eingabe gibt es deshalb nicht.

Test: Backup starten, Code aus der App eintragen, *Bestätigen*. Erwartet: „Backup gespeichert“.

### Testschritte

1. Karte → *Einstellungen → Backup der Einstellungen*, Kennwort eintragen, *Backup jetzt erstellen*.
2. Erscheint der orange Hinweis: Taste an der Box drücken oder den angezeigten Code am Telefon wählen.
3. Erwartet: „Backup gespeichert“ und die Datei in der Liste.
4. Gegenprobe: noch einmal starten und auf *Abbrechen* tippen.

## Modul „Anrufe“ vollständig

*Module → Anrufe* öffnen. Erwartet: Reiter Anrufbeantworter, Statistik und Einstellungen wie in der Karte *FRITZ!Box Anrufe*. Eigene Vorgaben unter `module_calls_config` haben Vorrang.

## Offene Frage

Die CPU-Temperatur steht seit 0.5.1 in der Experimentell-Registry (Badge in der Karte), die Option bleibt wegen der Abfrage der Weboberfläche bestehen. Bitte bestätigen oder korrigieren. Außerdem: Du hast geschrieben, dass das WLAN im HTTPS-Modus funktioniert und die CPU-Temperatur in *FRITZ!Box Netzwerk*. Soll die WLAN-Anzeige im HTTPS-Modus als „geprüft“ geführt werden?
