# SHA256 (Inhalt ab Zeile 2, d.h. dieser Datei ohne diese erste Zeile): 2358b5e7a3e781372059828f77082d7f6bb8a88badd8b165c3999750813a17b7
"""Konstanten der Integration FRITZ!Box Manager."""

from __future__ import annotations

from typing import Final

from homeassistant.const import Platform

DOMAIN: Final = "fritzbox_manager"

# Version dieser Integration. MUSS mit manifest.json und CARD_VERSION in der
# Karte (www/fritzbox-manager-card.js) identisch sein (Prüfung vor dem Release).
VERSION: Final = "0.6.0"
GITHUB_REPO: Final = "Meine-smarte-Welt/fritzbox_manager"
GITHUB_RELEASES_URL: Final = f"https://github.com/{GITHUB_REPO}/releases"
MANUFACTURER: Final = "AVM"

PLATFORMS: Final = [
    Platform.SENSOR,
    Platform.BINARY_SENSOR,
    Platform.SWITCH,
    Platform.BUTTON,
]

# --- Verbindung -------------------------------------------------------------
DEFAULT_HOST: Final = "fritz.box"
DEFAULT_USERNAME: Final = "admin"
REQUEST_TIMEOUT: Final = 10

# --- Optionen ---------------------------------------------------------------
CONF_SCAN_INTERVAL: Final = "scan_interval"
CONF_EVENTS_ENABLED: Final = "events_enabled"
CONF_CPU_TEMPERATURE: Final = "cpu_temperature"
DEFAULT_SCAN_INTERVAL: Final = 30
MIN_SCAN_INTERVAL: Final = 10
MAX_SCAN_INTERVAL: Final = 600
DEFAULT_EVENTS_ENABLED: Final = True
# Experimentell: nutzt die nicht öffentlich dokumentierte query.lua der Box.
DEFAULT_CPU_TEMPERATURE: Final = False

# --- Experimentelle Funktionen (ungeprüft, aber immer aktiv und gekennzeichnet) ---------
# Seit 0.5.1 gibt es keinen Hauptschalter und keinen Schalter je Funktion mehr
# (Regelwerk 12, Teil 0.5). Gespeicherte Werte früherer Versionen werden ignoriert.
# Registry, Karte (EXPERIMENTAL) und EXPERIMENTELL.md müssen schlüsselgleich sein.
LEGACY_EXPERIMENTAL_KEYS: Final = ("experimental_enabled", "backup_enabled")
YOUTUBE_URL: Final = "https://www.youtube.com/@meinesmartewelt?sub_confirmation=1"
LINKTREE_URL: Final = "https://meinesmartewelt.de/linktree"
CONF_BACKUP_KEEP: Final = "backup_keep"
DEFAULT_BACKUP_KEEP: Final = 10
MIN_BACKUP_KEEP: Final = 1
MAX_BACKUP_KEEP: Final = 50
EXPERIMENTAL_FEATURES: Final = {
    "backup": {"since": "0.5.0", "icon": "mdi:backup-restore"},
    "backup_confirm": {"since": "0.6.0", "icon": "mdi:shield-key-outline"},
    "calls_full": {"since": "0.6.0", "icon": "mdi:phone-settings"},
    "backup_authenticator": {"since": "0.6.0", "icon": "mdi:cellphone-key"},
    # Bleibt eine Option (Standard aus), weil sie die Weboberfläche der Box abfragt.
    "cpu_temperature": {"since": "0.5.0", "icon": "mdi:thermometer", "option": CONF_CPU_TEMPERATURE},
}

# --- Backup der FRITZ!Box-Einstellungen --------------------------------------------
# Ordner innerhalb des Home-Assistant-Konfigurationsordners. Der Name ist fest
# (kein frei wählbarer Pfad), damit nie außerhalb davon geschrieben wird.
BACKUP_DIR_NAME: Final = "fritzbox_manager_backups"
BACKUP_SUFFIX: Final = ".export"
BACKUP_MAX_BYTES: Final = 64 * 1024 * 1024
BACKUP_PASSWORD_MAX: Final = 128

# --- Home-Assistant-Ereignisse (abschaltbar, beim Start nur Ausgangszustand) --
EVENT_INTERNET_OFFLINE: Final = f"{DOMAIN}_internet_offline"
EVENT_INTERNET_ONLINE: Final = f"{DOMAIN}_internet_online"
EVENT_IP_CHANGED: Final = f"{DOMAIN}_ip_changed"
EVENT_UPDATE_AVAILABLE: Final = f"{DOMAIN}_update_available"
# Experimentell: Backup gespeichert.
EVENT_BACKUP_CREATED: Final = f"{DOMAIN}_backup_created"

# --- Karte / Frontend -------------------------------------------------------
CARD_URL_BASE: Final = f"/{DOMAIN}_files"
CARD_FILENAME: Final = "fritzbox-manager-card.js"
CARD_STATIC_URL: Final = f"{CARD_URL_BASE}/{CARD_FILENAME}"

# --- WebSocket --------------------------------------------------------------
WS_SUBSCRIBE: Final = f"{DOMAIN}/subscribe"
WS_ACTION: Final = f"{DOMAIN}/action"

ACTION_SET_WLAN: Final = "set_wlan"
ACTION_REBOOT: Final = "reboot"
ACTION_RECONNECT: Final = "reconnect"
ACTION_CHECK_UPDATE: Final = "check_update"
ACTION_SET_OPTION: Final = "set_option"
ACTION_CLEAR_EVENTS: Final = "clear_events"
ACTION_CREATE_BACKUP: Final = "create_backup"
ACTION_CANCEL_BACKUP: Final = "cancel_backup"
ACTION_BACKUP_CODE: Final = "backup_code"
ACTIONS: Final = (
    ACTION_SET_WLAN,
    ACTION_REBOOT,
    ACTION_RECONNECT,
    ACTION_CHECK_UPDATE,
    ACTION_SET_OPTION,
    ACTION_CLEAR_EVENTS,
    ACTION_CREATE_BACKUP,
    ACTION_CANCEL_BACKUP,
    ACTION_BACKUP_CODE,
)
# Optionen, die die Karte über ``set_option`` ändern darf (Allowlist).
SETTABLE_OPTIONS: Final = (
    CONF_SCAN_INTERVAL,
    CONF_EVENTS_ENABLED,
    CONF_CPU_TEMPERATURE,
    CONF_BACKUP_KEEP,
)

# --- Services ---------------------------------------------------------------
SERVICE_REBOOT: Final = "reboot"
SERVICE_RECONNECT: Final = "reconnect"
SERVICE_SET_WLAN: Final = "set_wlan"
SERVICE_CHECK_UPDATE: Final = "check_for_update"
SERVICE_CREATE_BACKUP: Final = "create_backup"

ATTR_ENTRY_ID: Final = "entry_id"
ATTR_WLAN: Final = "wlan"
ATTR_ENABLED: Final = "enabled"
ATTR_PASSWORD: Final = "password"

# Maximale Zahl gemerkter Ereignisse im Protokoll (seit Start).
MAX_LOG_ENTRIES: Final = 100
